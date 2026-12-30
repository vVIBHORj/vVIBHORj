<!--
  Design notes
  - Single accent: violet (#8b5cf6) on GitHub-dark neutrals (#0d1117 / #161b22)
  - Two "modes" (AI builder / product thinker) mirrored in every section
  - Numbers over adjectives: every claim comes from the resumes
-->

<img src="https://capsule-render.vercel.app/api?type=waving&height=200&color=0:0d1117,50:5b21b6,100:8b5cf6&text=VIBe%20&fontColor=ffffff&fontSize=52&fontAlignY=38&desc=Diet%20coke%20with%20espresso%20and%20lemon&descSize=18&descAlignY=58&animation=fadeIn" width="100%" alt="VIBe banner"/>

<div align="center">

![Typing SVG (→ readme-typing-svg.demolab.com)](https://github.com/vVIBHORj)

!AI Engineer (→ img.shields.io)
!Product (→ img.shields.io)



</div>
<div align="center">
<img src="https://komarev.com/ghpvc/?username=vVIBHORj&style=flat-square&color=8b5cf6&label=PROFILE+VIEWS" alt="Profile views"/>
</div>


<br/>

## ⚡ TL;DR

> I build AI systems **and** decide what's worth building. Same person writes the LangGraph pipeline and the PRD for it.

+ Engineer  →  RAG, LLM evaluation, graph data pipelines, ML models
+ Product   →  discovery, MVP scoping, roadmaps, trust metrics, GTM
+ Mindset   →  build → break → debug → learn → repeat 🔁
<br/>

## 🎛️ Two Modes, One Brain

<table>
<tr>
<td width="50%" valign="top">

### 🧠 Builder mode
**What I ship**

- 🔎 Corrective-RAG pipelines with groundedness checks
- 🕸️ Fault-tolerant data systems on **Neo4j**
- 🧪 LLM evaluation & cost/quality routing
- 🗣️ NLP for code-mixed (Hinglish) text
- 📉 Bayesian / Kalman-filter trust scoring

</td>
<td width="50%" valign="top">

### 🚀 Product mode
**How I decide**

- 🧭 Market sizing, positioning & white-space hunting
- 📐 PRDs, MVP scoping, ruthless prioritization
- 🧑‍🤝‍🧑 User research & psychology-grounded UX
- 📊 Success metrics before features
- 🤝 Aligning eng, data & stakeholders via Jira

</td>
</tr>
</table>

<br/>

## 📈 Receipts

<div align="center">

| 🎯 **89%** | 🗄️ **Millions** | 💬 **6,000+** | 🏆 **#4 / 450+** | 🥇 **1st** | 🌍 **$53–58B** |
|:---:|:---:|:---:|:---:|:---:|:---:|
| prediction accuracy on psychometric NLP model | records processed by a resumable Neo4j pipeline | real Hinglish messages used to validate sentiment | Smart India Hackathon team rank | Ideathon 2.0, healthcare AI | elder-care market sized for SANGAM |

</div>

<br/>

## 🧱 Projects

<details open>
<summary><b>🧠 ChatLens — Corrective-RAG chat analyzer</b> &nbsp;·&nbsp; <i>flagship</i></summary>
<br/>

!Python (→ img.shields.io)
!LangGraph (→ img.shields.io)
!Ollama (→ img.shields.io)
!Pandas (→ img.shields.io)

| | |
|---|---|
| **🛠️ Engineering** | Fully local **CRAG** pipeline (LangGraph + Ollama) that turns WhatsApp exports into a queryable Q&A system. An LLM grader rewrites and retries weak retrievals; a second LLM pass verifies **groundedness** on every answer. |
| **🧪 Evaluation** | Hinglish-aware sentiment via batched local-LLM calls, outperforming rule-based English lexicons across **6,000+** real code-mixed messages. |
| **🚀 Product** | 100% offline, **zero API cost**, no data leaves the device. Analytics layer (sentiment, response time, engagement) is deterministic Pandas, fully decoupled from the LLM. |

</details>

<details>
<summary><b>🛰️ SatView — what was overhead, and what did it see?</b> &nbsp;·&nbsp; <i>in progress</i></summary>
<br/>

!Ollama (→ img.shields.io)
!Web App (→ img.shields.io)
!Open Data (→ img.shields.io)

| | |
|---|---|
| **🛠️ Engineering** | Enter a date, time and location and SatView shows which satellites were above that spot, plus the public imagery they captured. A local **Ollama** model sits on top to help explain what you're looking at. |
| **📊 Data** | Built only on publicly available, free data sources. No paid APIs, no gated imagery. |
| **🚀 Product** | One question, three inputs, one answer. A plan document covers which data is public and what the first version includes. |

</details>

<details>
<summary><b>📖 Book Scene — turn a book into a living ASCII picture</b> &nbsp;·&nbsp; <i>in progress</i></summary>
<br/>

!Python (→ img.shields.io)
!Gemini (→ img.shields.io)
!Terminal (→ img.shields.io)

| | |
|---|---|
| **🛠️ Engineering** | Type a book's name in the terminal and a second screen animates a colored ASCII scene of its most important person, place or object, drawn from the book's own words in sequence. Gemini handles the language side. |
| **📐 Scoping** | Public-domain books only, so the source text is always free to use. The canvas adapts to the size of the terminal window. |
| **🚀 Product** | Starts as a simple terminal app: ask for a book, open a second screen, build the scene. Plan first, then code. |

</details>

<details>
<summary><b>⚡ Cost-Aware LLM Router</b></summary>
<br/>

!Python (→ img.shields.io)
!FastAPI (→ img.shields.io)
!DuckDB (→ img.shields.io)
!LightGBM (→ img.shields.io)

| | |
|---|---|
| **🛠️ Engineering** | Routes prompts across a **3-tier Qwen3** pool using per-model quality predictors, trained on a ~2,000-prompt benchmark (reasoning, coding, factuality). |
| **📊 Data** | Outcome-matrix pipeline logs quality, tokens, latency and cost into a versioned **DuckDB/Parquet** telemetry store. |
| **🚀 Product** | Benchmarked against fixed-tier, heuristic and TF-IDF routers: the question isn't "which model is best", it's "which model is *worth it* for this prompt". |

</details>

<details>
<summary><b>🧓 SANGAM — Elder-care & community platform</b></summary>
<br/>

!TypeScript (→ img.shields.io)
!Product Strategy (→ img.shields.io)
!UX Research (→ img.shields.io)

| | |
|---|---|
| **🧭 Strategy** | Sized a **$53–58B** market (→ **$114.6B by 2034**) and found the white space: no one pairs a clinical safety net with a real peer community. |
| **📐 Scoping** | Phased MVP with dual senior/caregiver accounts, medication reminders, SOS alerts and a community feed. Companion-matching and video were cut on purpose to reduce onboarding complexity. |
| **🎨 UX** | Psychology-grounded design system (vision, cognitive load, motor control, trust) turning ageing research into concrete requirements. |

</details>

<details>
<summary><b>🕸️ More builds</b></summary>
<br/>

- **🔍 onion-keyword-crawler**: OSINT / threat-intel tool that searches multiple .onion engines, then recursively crawls keyword-relevant pages, with incremental JSON persistence so interrupted runs lose nothing. Built for authorized research.
- **🛡️ Malware-analysis-system**: Feature-based ML detector with 20+ engineered features and scoring-based prioritization (Scikit-learn, MySQL).
- **👄 Lip_Net**: Deep-learning notebook exploring lip reading from video.

</details>

<br/>

## 🛠️ Stack

<div align="center">

**Languages & Data**

!Python (→ img.shields.io)
!C++ (→ img.shields.io)
!SQL (→ img.shields.io)
!TypeScript (→ img.shields.io)
!Pandas (→ img.shields.io)
!NumPy (→ img.shields.io)
!DuckDB (→ img.shields.io)
!Neo4j (→ img.shields.io)

**AI / ML**

!PyTorch (→ img.shields.io)
!TensorFlow (→ img.shields.io)
!scikit-learn (→ img.shields.io)
!LangChain (→ img.shields.io)
!LangGraph (→ img.shields.io)
!Ollama (→ img.shields.io)
!Gemini (→ img.shields.io)
!FastAPI (→ img.shields.io)
!MLflow (→ img.shields.io)
!Docker (→ img.shields.io)
!Kubernetes (→ img.shields.io)
!DVC (→ img.shields.io)
!Weights & Biases (→ img.shields.io)
!GitHub Actions (→ img.shields.io)

RAG Corrective RAG LLM Evaluation Groundedness Checking Prompt Engineering Vector DBs NLP Bayesian Inference

**Product & Tools**

!Jira (→ img.shields.io)
!Confluence (→ img.shields.io)
!Figma (→ img.shields.io)
!Notion (→ img.shields.io)
!Postman (→ img.shields.io)
!Power BI (→ img.shields.io)
!Git (→ img.shields.io)
!Jupyter (→ img.shields.io)
!VS Code (→ img.shields.io)

Roadmapping PRDs MVP Scoping Market Sizing Competitive Analysis User Research Agile / Scrum

</div>

<br/>

## 📊 Activity

<div align="center">

<img src="https://streak-stats.demolab.com/?user=vVIBHORj&theme=tokyonight&hide_border=true&background=0d1117&ring=8b5cf6&fire=a78bfa&currStreakLabel=a78bfa" alt="GitHub streak"/>

</div>

<div align="center">
<img src="https://komarev.com/ghpvc/?username=vVIBHORj&style=flat-square&color=8b5cf6&label=PROFILE+VIEWS" alt="Profile views"/>
</div>

<br/>

## 🧩 Currently

+ Building: local-first AI systems that don't hallucinate quietly
+ Shipping: SatView (satellite lookup on free data) and Book Scene (books as ASCII art)
+ Exploring: LLM routing, evaluation and cost-quality tradeoffs
+ Learning: how great AI products get scoped, measured and shipped
+ Open to: AI/ML engineering and AI product roles
<br/>

<div align="center">

<sub>

☕ coffee → code  ·  💡 idea → prototype  ·  🐛 bug → lesson  ·  🚀 project → product
</sub>


</div>

<img src="https://capsule-render.vercel.app/api?type=waving&height=100&color=0:8b5cf6,50:5b21b6,100:0d1117&section=footer" width="100%" alt="footer"/>
