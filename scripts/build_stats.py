"""Draw the contribution map and the stats card for the profile README.

Reads only public GitHub data and needs only the Python standard library:
    python scripts/build_stats.py

Lettering is stored as outlines in glyphs.json (VT323 and Dela Gothic One, both
SIL Open Font License), because images in a README cannot load web fonts.
"""
import collections
import datetime as dt
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

USER = os.environ.get("PROFILE_USER", "vVIBHORj")
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "retro"
GLYPHS = json.loads((ROOT / "scripts" / "glyphs.json").read_text(encoding="utf-8"))
INK, BONE, RED, BLUE, YEL, MINT, DIM = "#0b1020", "#f4ead2", "#ff5c3e", "#68c8ff", "#ffc740", "#7ee8be", "#7488b8"
LEVELS = [(".", "#3a4c74"), ("+", "#3d86b8"), ("x", BLUE), ("#", YEL), ("@", RED)]


def get(url):
    headers = {"User-Agent": "profile-readme-stats"}
    token = os.environ.get("GITHUB_TOKEN")
    if token and url.startswith("https://api.github.com/"):
        headers["Authorization"] = f"Bearer {token}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as r:
        return r.read().decode("utf-8")


def contributions():
    """[(date, level, count)] for the past year, oldest first."""
    page = get(f"https://github.com/users/{USER}/contributions")
    counts = {}
    for cell, text in re.findall(r'<tool-tip[^>]*\bfor="([^"]+)"[^>]*>([^<]*)', page):
        n = re.match(r"([\d,]+) contribution", text.strip())
        counts[cell] = int(n[1].replace(",", "")) if n else 0
    days = []
    for tag in re.findall(r"<td[^>]*data-date=[^>]*>", page):
        a = dict(re.findall(r'([\w-]+)="([^"]*)"', tag))
        days.append((dt.date.fromisoformat(a["data-date"]), int(a["data-level"]), counts.get(a["id"], 0)))
    if len(days) < 350 or not counts:
        sys.exit("GitHub's contribution page has changed; keeping the old cards.")
    return sorted(days)


def repos():
    found, page = [], 1
    while True:
        batch = json.loads(get(f"https://api.github.com/users/{USER}/repos?per_page=100&page={page}"))
        found += [r for r in batch if not r["fork"]]
        if len(batch) < 100:
            return found
        page += 1


class Card:
    def __init__(self, w, h, strip, kanji, color, label):
        self.w, self.h, self.strip, self.kanji, self.color, self.label = w, h, strip, kanji, color, label
        self.used, self.body = {}, []

    def width(self, text, size, font="mono"):
        return sum(GLYPHS[font].get(c, [400])[0] for c in text) * size / 1000

    def text(self, x, y, text, size, fill, font="mono", anchor="start"):
        """Place text with its baseline at y, reusing one outline per character."""
        w = self.width(text, size, font)
        x -= {"start": 0, "middle": w / 2, "end": w}[anchor]
        s, pen, uses = size / 1000, 0, []
        for c in text:
            if c in GLYPHS[font]:
                adv, path = GLYPHS[font][c]
                key = self.used.setdefault((font, c), (f"g{len(self.used)}", path))[0]
                uses.append(f'<use href="#{key}" x="{pen}"/>')
                pen += adv
            else:
                pen += 400
        return f'<g fill="{fill}" transform="translate({x:.1f} {y:.1f}) scale({s:.4f})">{"".join(uses)}</g>'

    def add(self, *parts):
        self.body += parts

    def save(self, name):
        w, h, c, s = self.w, self.h, 26, self.strip
        size = min(s * .74, h * .8 / len(self.kanji))
        mid = (len(self.kanji) - 1) / 2
        kanji = "".join(self.text(s / 2, h / 2 + (i - mid) * size * 1.06 + size * .36, k, size, INK, "display", "middle")
                        for i, k in enumerate(self.kanji))
        defs = "".join(f'<path id="{k}" d="{p}"/>' for k, p in self.used.values())
        edge = f"M0 0H{w - c}L{w} {c}V{h}H{c}L0 {h - c}Z"
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{self.label}">'
               "<style>.s{animation:s 7s linear infinite}@keyframes s{0%,9%,100%{opacity:1}3%{opacity:.25}}"
               "@media (prefers-reduced-motion:reduce){.s{animation:none}}</style>"
               f'<defs>{defs}</defs><path d="{edge}" fill="{self.color}"/>'
               f'<path d="M{s} 5H{w - c - 2}L{w - 5} {c + 2}V{h - 5}H{s}Z" fill="{INK}"/>{kanji}{"".join(self.body)}</svg>\n')
        (OUT / name).write_text(svg, encoding="utf-8", newline="\n")


def scan(i, n, inner):
    """Wrap one column so a bright scan line appears to sweep across the card."""
    return f'<g class="s" style="animation-delay:{i / n * 3.5:.2f}s">{inner}</g>'


def by_week(days):
    first = days[0][0] - dt.timedelta((days[0][0].weekday() + 1) % 7)
    weeks = collections.defaultdict(list)
    for d, level, n in days:
        weeks[(d - first).days // 7].append((d, level, n))
    return [weeks[k] for k in sorted(weeks)]


def draw_map(weeks, total):
    card = Card(1200, 330, 120, "記録", BLUE, f"Contribution map: {total:,} contributions in the last year")
    x0, y0, step, row = 152, 92, 1018 / len(weeks), 27
    starts = [i for i, w in enumerate(weeks) if i == 0 or w[0][0].month != weeks[i - 1][0][0].month]
    for i, week in enumerate(weeks):
        x, cells = x0 + i * step, ""
        if i in starts and i < len(weeks) - 2 and not {i + 1, i + 2} & set(starts):  # leave room for the label
            card.add(card.text(x, 62, week[0][0].strftime("%b").upper(), 26, DIM))
        for d, level, _ in week:
            y, (ch, col) = y0 + ((d.weekday() + 1) % 7) * row, LEVELS[level]
            if level:
                cells += f'<rect x="{x:.1f}" y="{y - 15}" width="{step - 2.5:.1f}" height="{row - 3}" fill="{col}" opacity=".22"/>'
            cells += card.text(x + (step - 2.5) / 2, y + 5, ch, 30, col, anchor="middle")
        card.add(scan(i, len(weeks), cells))
    card.add(card.text(x0, 303, f"{total:,} contributions in the last year", 32, BONE))
    x = 1168 - 250
    card.add(card.text(x, 303, "less", 28, DIM))
    for k, (ch, col) in enumerate(LEVELS):
        card.add(card.text(x + 66 + k * 26, 303, ch, 32, col, anchor="middle"))
    card.add(card.text(1168, 303, "more", 28, DIM, anchor="end"))
    card.save("contributions.svg")


def draw_stats(days, weeks, total, own):
    active = sum(1 for d in days if d[2])
    best = run = 0
    for d in days:
        run = run + 1 if d[2] else 0
        best = max(best, run)
    card = Card(1200, 470, 120, "統計", YEL, f"Stats: {total:,} contributions, {active} active days, "
                f"longest streak {best} days, {len(own)} public projects")
    for k, (n, label, col) in enumerate(((total, "contributions", RED), (active, "active days", BLUE),
                                         (best, "longest streak", YEL), (len(own), "public projects", MINT))):
        x = 152 + k * 258
        card.add(card.text(x, 98, f"{n:,}", 70, col, "display"), card.text(x, 136, label, 30, BONE))
    card.add(f'<path d="M152 168H1168" stroke="{DIM}" stroke-width="2" stroke-dasharray="8 6" opacity=".6"/>')

    card.add(card.text(152, 212, "contributions by week", 30, BONE))
    sums = [sum(n for _, _, n in w) for w in weeks]
    top, rows, step = max(sums) or 1, 9, 540 / len(weeks)
    for i, n in enumerate(sums):
        tall = max(1, round(n / top * rows)) if n else 0
        col = RED if n == top else BLUE
        bar = "".join(card.text(152 + i * step, 430 - r * 20, "#", 25, col) for r in range(tall))
        card.add(scan(i, len(sums), bar or card.text(152 + i * step, 430, ".", 25, "#3a4c74")))

    card.add(card.text(752, 212, "projects by main language", 30, BONE))
    langs = collections.Counter(r["language"] for r in own if r["language"]).most_common(5)
    for k, (name, n) in enumerate(langs):
        y, fill = 262 + k * 42, max(1, round(n / langs[0][1] * 17))
        name = {"Jupyter Notebook": "Jupyter"}.get(name, name)
        card.add(card.text(752, y, name, 30, DIM if k else BONE), card.text(904, y, "#" * fill, 30, (RED, YEL, BLUE, MINT, BONE)[k]),
                 card.text(904 + fill * 12, y, "." * (17 - fill), 30, "#3a4c74"), card.text(1168, y, str(n), 30, BONE, anchor="end"))
    card.save("stats.svg")


if __name__ == "__main__":
    days, own = contributions(), repos()
    weeks, total = by_week(days), sum(d[2] for d in days)
    draw_map(weeks, total)
    draw_stats(days, weeks, total, own)
    print(f"{total} contributions over {len(days)} days, {len(own)} projects")
