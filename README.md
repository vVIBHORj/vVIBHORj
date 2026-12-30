<img src="https://raw.githubusercontent.com/vVIBHORj/vVIBHORj/main/assets/ascii_art.png" align="right" width="42%" alt="Halftone drawing of a classical statue deep in thought over a laptop">

# VIBe

**I build AI systems and decide what's worth building.**

The same person writes the LangGraph pipeline and the PRD for it. Most of what I make runs on my own laptop, on a 4 GB GPU, with no cloud API behind it.

I'm looking for AI/ML engineering and AI product roles.

**Start with these four**

- [ADV/LAB](https://github.com/vVIBHORj/Adversarial_LLM) attacks local LLMs, then patches them
- [OpsWingman](https://github.com/vVIBHORj/OPS_wingman) keeps AI agents away from the refund button
- [ChatLens](https://github.com/vVIBHORj/chatlens_v2) answers questions about your chats, with receipts
- [SWARMFORGE](https://github.com/vVIBHORj/SWARMFORGE) coordinates 100 drones against 150 threats

<br clear="both">

## Top projects

### [ADV/LAB](https://github.com/vVIBHORj/Adversarial_LLM): which local model holds up under attack?

<a href="https://github.com/vVIBHORj/Adversarial_LLM"><img src="https://raw.githubusercontent.com/vVIBHORj/Adversarial_LLM/main/docs/images/live-battle.png" width="100%" alt="ADV/LAB live battle screen: a red team model's robot army attacks a target model's fortress while attack results update below"></a>

A red-team model writes prompt injections, a target model tries to survive them, and a blue-team loop proposes a fix. The fix is kept only if it blocks the attacks without breaking normal requests. You can watch it happen as a robot battle.

- Draws on **1,215 test cases** from four security datasets
- Rule-based checks come first, and no model grades itself
- In my runs, `qwen2.5:3b` scored **90.7 out of 100** and `llama3.2` scored **60**

<sub>Python, FastAPI, React, TypeScript, SQLite, Ollama</sub>

<br>

<table>
<tr>
<td width="50%" valign="top">

<a href="https://github.com/vVIBHORj/OPS_wingman"><img src="https://raw.githubusercontent.com/vVIBHORj/OPS_wingman/main/docs/images/02_governance_approvals.png" width="100%" alt="OpsWingman approval queue showing high-risk actions waiting for a supervisor"></a>

### [OpsWingman](https://github.com/vVIBHORj/OPS_wingman)

**The AI proposes. Ordinary code decides.**

An operations center for online stores that brings orders, payments, shipping and support together. An agent can suggest a refund or a cancellation, but policy rules check it and risky actions wait for a human.

- **255 passing tests** in the backend suite
- Policy citations attached to approval requests

<sub>FastAPI, Next.js, PostgreSQL, pgvector, Docker</sub>

</td>
<td width="50%" valign="top">

<a href="https://github.com/vVIBHORj/SWARMFORGE"><img src="https://raw.githubusercontent.com/vVIBHORj/SWARMFORGE/main/runs/benchmarks/viewer_screenshot.png" width="100%" alt="SWARMFORGE 3D viewer with defending drones intercepting incoming threats above two domed bases"></a>

### [SWARMFORGE](https://github.com/vVIBHORj/SWARMFORGE)

**A drone-swarm defense simulator with a live 3D view.**

GPU physics, Kalman tracking and multi-agent reinforcement learning, compared against classical methods. It is a purely synthetic simulation.

- **82.8%** intercepted at 100 vs 150, up from 46.5% for a greedy baseline
- The auction algorithm and my trained policy finished about level, and I report both

<sub>PyTorch, CUDA, PettingZoo, Three.js</sub>

</td>
</tr>
</table>

### [ChatLens](https://github.com/vVIBHORj/chatlens_v2): ask your WhatsApp history a question

Every answer cites the exact messages it came from, and ChatLens declines when the evidence isn't there. It understands Hinglish, and your chats never leave your device.

I added a guard that throws out misleading evidence before the model sees it, then measured the difference on a 12-case benchmark:

| | Before | After |
|:---|---:|---:|
| Handled correctly overall | 50.0% | **83.3%** |
| Declined when it should | 60.0% | **100%** |
| Average time per question | 9.19 s | **7.92 s** |

<sub>LangGraph, Ollama, ChromaDB, SQLite FTS5, Streamlit</sub>

## More work

**AI and machine learning**

| Project | What it does |
|:---|:---|
| [Anti-UAV Swarm](https://github.com/vVIBHORj/swarm-uav-tracking-mappo) | Three drones learn to track four evasive targets. They kept **75.8% coverage** under heavy occlusion, where rule-based baselines managed 24–52%. |
| [LocalLLM Guard](https://github.com/vVIBHORj/LLM_GAURD) | Tests local models for speed, accuracy, safety and RAG quality, to find the ones worth running on a 4 GB GPU. |
| [Cost-Aware LLM Router](https://github.com/vVIBHORj/cost-aware-LLM-router) | Aims to send each prompt to the cheapest model that can handle it. The 2,300-prompt benchmark and scoring are built; training the router is next. |

**Security and signals**

| Project | What it does |
|:---|:---|
| [Who Is Compromised?](https://github.com/vVIBHORj/Who_Is_Compromised_) | Western Command Challenge 1. Searched **2.8 million log rows** from 248 desktops and flagged 7 as compromised, with evidence for each. |
| [Audio Cleanup](https://github.com/vVIBHORj/audio_cleanup) | Western Command Challenge 2. Restores noisy radio recordings and transcribes them offline, raising signal-to-noise from **4.3 to 11.2 dB**. |
| [Onion Keyword Crawler](https://github.com/vVIBHORj/onion-keyword-crawler) | Threat-intelligence search across several `.onion` engines, built for authorized research. |

**Product and design**

| Project | What it does |
|:---|:---|
| [SANGAM](https://github.com/vVIBHORj/sangam-application) | Elder care for seniors, families and caregivers. I sized the market at **$53–58B**, scoped the MVP and built the app in React. |
| [LIGHT](https://github.com/vVIBHORj/project-light) | A friendship and dating app for India with no swiping, match scores or infinite feed. The React Native interface comes first; the backend is planned. |

**For fun**

| Project | What it does |
|:---|:---|
| [Oil Pastel](https://github.com/vVIBHORj/oil_pastel) | Repaints a photo in oil pastel, one patch at a time, while you watch. |
| [ASCII Arts](https://github.com/vVIBHORj/ascii_arts) | Animated campsites and lakesides, including one that moves through four seasons. |

## In progress

- **[SatView](https://github.com/vVIBHORj/SatView)** tells you which satellites passed over a place at a given time. The orbit engine works; finding the photos they took is next.
- **Book Scene** turns a public-domain book into an animated ASCII picture in your terminal.

## Track record

- **1st place**, Ideathon 2.0, in healthcare AI
- **4th of 450+ teams**, Smart India Hackathon
- **89% accuracy** on a psychometric NLP model
- **Millions of records** processed by a Neo4j pipeline that resumes where it stopped

## What I work with

| | |
|:---|:---|
| **Languages** | Python, TypeScript, C++, SQL |
| **LLM systems** | LangGraph, LangChain, Ollama, ChromaDB, Gemini API, RAG, evaluation, red teaming |
| **Machine learning** | PyTorch, TensorFlow, scikit-learn, LightGBM, MLflow, Weights & Biases, DVC |
| **Data and backend** | FastAPI, PostgreSQL, Neo4j, DuckDB, SQLite, Pandas, NumPy |
| **Frontend** | React, Next.js, React Native, Three.js |
| **Shipping** | Docker, Kubernetes, GitHub Actions, Git, Postman |
| **Product** | User research, market sizing, PRDs, MVP scoping, Jira, Confluence, Figma, Notion, Power BI |

<br>

<div align="center">

Fueled by Diet Coke with espresso and lemon.

</div>
