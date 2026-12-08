<div align="center">

<img src="assets/banner.svg" alt="Kushagra Tewari: I build ML systems end to end" width="100%">

<br>

[![LinkedIn](https://img.shields.io/badge/LinkedIn-kushagra--tewari-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/kushagra-tewari-536a92332)
[![Email](https://img.shields.io/badge/Email-kushagratewari.eng%40gmail.com-EA4335?style=for-the-badge&logo=gmail&logoColor=white)](mailto:kushagratewari.eng@gmail.com)
[![Codolio](https://img.shields.io/badge/Codolio-Kushu__12-1f6feb?style=for-the-badge)](https://codolio.com/profile/Kushu_12)

**[Flagship](#-flagship-ringbreaker) · [Team projects](#-team-projects) · [Building next](#-building-next) · [Experience](#-experience) · [More work](#-more-projects) · [Skills](#-skills)**

</div>

> B.E. student in **Robotics & Artificial Intelligence** at Dayanand Sagar College of Engineering, Bengaluru (2024–2028).
> I build ML, LLM and RAG systems in Python and PyTorch, and I'm looking for **AI/ML and software engineering internships**.
> Right now I'm digging into **LLM security** (prompt injection, guardrails, measuring hallucination and retrieval quality in RAG) and building a three-project series of industry-style ML systems.

<img src="assets/stats.svg" alt="3 hackathon builds, 3 roles, 1,200+ problems solved, 53 contests" width="100%">

## 🔥 Flagship: RingBreaker
<a href="https://github.com/Kushagra514/ringbreaker"><img src="assets/ringbreaker.svg" alt="RingBreaker: real-time money-laundering-ring detection" width="100%"></a>

The first project of the series, built end to end and open source: from leakage-free features and a causal GNN, to a live
Kafka → Redis → LightGBM service **whose scores match the offline pipeline exactly**, to ring mining and an investigator console.
What I'm proudest of is the discipline around it: strict temporal splits, thresholds fixed on validation, every caveat written
next to the number it qualifies, and a repo history you can read like a build log.
**[Read the repo →](https://github.com/Kushagra514/ringbreaker)**

## 🤝 Team projects
Hackathon and collaborative builds, where I worked with other people on a shared codebase.

<table>
<tr>
<td width="50%" valign="top"><a href="https://github.com/Kaushik142006/ASHA-Voice-Copilot"><img src="assets/asha.svg" alt="ASHA Voice Copilot"></a></td>
<td width="50%" valign="top"><img src="assets/traceproof.svg" alt="TraceProof"></td>
</tr>
<tr>
<td valign="top"><sub>Risk levels always come from a deterministic rule engine; AI services only turn speech into text, text into fields and questions into search filters. Flags only, does not diagnose; fictional data. Docker one-command demo, CI with a keyless smoke test. <a href="https://github.com/Kaushik142006/ASHA-Voice-Copilot">Code</a></sub></td>
<td valign="top"><sub>Gemini proposes causes, plain code checks them against real traces, logs and events, and a human approves any fix. Built for CODERED'26 with two teammates; I own the backend (collectors, checks, Gemini loop, API). Private repo, happy to walk through it.</sub></td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://team-nexe.onrender.com/"><img src="assets/nexen.svg" alt="Team NEXEN"></a></td>
<td width="50%" valign="top"><a href="https://github.com/Kushagra514/Mech-v3"><img src="assets/mechai.svg" alt="MECH-AI"></a></td>
</tr>
<tr>
<td valign="top"><sub>Chronological split with no leakage. The live dashboard is a historical backtest, not an operational system. <a href="https://team-nexe.onrender.com/">Live dashboard</a>. Private repo.</sub></td>
<td valign="top"><sub>Local LLM (Ollama) writes build123d CAD code or fills templates; a Gradio UI runs a stress/strain/safety-factor simulation with scikit-learn models trained on manufacturing data. <a href="https://github.com/Kushagra514/Mech-v3">Code</a></sub></td>
</tr>
</table>

## 🧭 Building next
<img src="assets/roadmap.svg" alt="Series roadmap: RingBreaker, Downshift, Encore" width="100%">

RingBreaker is built and being hardened (multi-seed confidence intervals are running now). **Downshift** and **Encore** are
planned and have no code yet, so I won't claim results for them until they exist.

## 💼 Experience

| | Role | What I did |
|---|---|---|
| 🤖 `Oct 2026 – now` | **ROS and Simulation Intern, Spaceborn** (remote) | Monarch robot simulation: natural walking, obstacle avoidance and sorting on a Unitree H1 humanoid in simulation. DERYK Beyond Intelligence trajectory prediction: a reproducible evaluation pipeline across three datasets (simulator, nuScenes mini, CDrone) with a shared data format, exporters and leakage-safe temporal windows. Benchmarked a constant-velocity baseline against a residual MLP and a graph neural network; the baseline won on every dataset and horizon, so no learned model was promoted. Private repo, happy to walk through it. |
| 📱 `Oct 2026 – now` | **Founding Team Member, Vyavahaar** (remote) | Voice-first Android app and FastAPI backend for senior citizens, with Hindi and English voice commands, a one-tap 112 SOS button, and CI. [Code](https://github.com/Kushagra514/Vyavahaar) |
| 🧪 `Nov 2025 – Feb 2026` | **AI/ML Intern, LettrBlack** (remote) | Explored the team's AI/ML work as a beginner, learning the tools and workflow. |

## 📚 More projects

| Project | What it is | Stack |
|---|---|---|
| [ResNet vs Plain CNNs from scratch](https://github.com/Kushagra514/Resnet-from-scratch-He-et-al.-2016-CVPR-) | Reproducing the degradation problem from He et al. (2016) on CIFAR-10 at depths 20, 32 and 50, with ablations and write-ups. Shorter training than the paper, so absolute accuracy is lower. | `PyTorch` |
| [RAG + Tool-Using AI Agent](https://github.com/Kushagra514/RAG-Tool-using-AI-Agent-from-scratch) | PDF ingestion, chunking and FAISS vector search, with LLM function calling over document search, web search and a calculator. Short-term and semantic long-term memory. CLI only, no reranking or evaluation yet. | `Python` `FAISS` `Sentence Transformers` `Groq` |
| [Resume-JD Matcher (QLoRA)](https://github.com/Kushagra514/fine_tuning) | Phi-2 (2.7B) fine-tuned with 4-bit QLoRA on 400 synthetic resume-job pairs. Scores are against synthetic references, so real-world accuracy is untested. | `PEFT/TRL` `bitsandbytes` `ROUGE` `BERTScore` |
| [Prompt-injection work on a RAG pipeline](https://github.com/Kushagra514/rag-pipeline-extension) | A fork I'm extending to study how guardrails and answer evaluation handle prompt injection and ungrounded answers. | `FastAPI` `FAISS` `RAGAS` |

<sub>Smaller learning projects: [backpropagation from scratch](https://github.com/Kushagra514/Backpropagation-from-scratch-Rumelhart-Hinton-Williams-1986-) (hand-derived gradients, checked against PyTorch autograd), a [GridWorld environment](https://github.com/Kushagra514/RL-grid-world-DQN) that I'm building toward a from-scratch DQN (in progress), and a [ROS 2 learning log](https://github.com/Kushagra514/Ros-Implementations) (URDF, RViz, custom nodes, lidar).</sub>

## 🧰 Skills
<table>
<tr>
<td valign="top" width="50%">

**Languages**
<br>![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![C++](https://img.shields.io/badge/C++-00599C?style=flat-square&logo=cplusplus&logoColor=white)
![Java](https://img.shields.io/badge/Java-ED8B00?style=flat-square&logo=openjdk&logoColor=white)
![C](https://img.shields.io/badge/C-A8B9CC?style=flat-square&logo=c&logoColor=black)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-4479A1?style=flat-square)

**ML / deep learning**
<br>![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
![LightGBM](https://img.shields.io/badge/LightGBM-02A388?style=flat-square)
![GNNs](https://img.shields.io/badge/GNNs-causal%20temporal-bc8cff?style=flat-square)
![QLoRA](https://img.shields.io/badge/LLM%20fine--tuning-QLoRA%20%2F%20PEFT-FFD21E?style=flat-square&logo=huggingface&logoColor=black)

**GenAI / retrieval**
<br>![RAG](https://img.shields.io/badge/RAG-FAISS-0467DF?style=flat-square)
![Embeddings](https://img.shields.io/badge/Sentence%20Transformers-embeddings-3B82F6?style=flat-square)
![Evals](https://img.shields.io/badge/evals-RAGAS%20%C2%B7%20ROUGE%20%C2%B7%20BERTScore-8957E5?style=flat-square)

</td>
<td valign="top" width="50%">

**Systems / tools**
<br>![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white)
![Kafka API](https://img.shields.io/badge/Redpanda-Kafka%20API-E2003B?style=flat-square&logo=apachekafka&logoColor=white)
![Prometheus](https://img.shields.io/badge/Prometheus-E6522C?style=flat-square&logo=prometheus&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black)
![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white)
![REST](https://img.shields.io/badge/REST%20APIs-555?style=flat-square)

**Robotics**
<br>![ROS 2](https://img.shields.io/badge/ROS%202-22314E?style=flat-square&logo=ros&logoColor=white)
![Simulation](https://img.shields.io/badge/Simulation-Unitree%20H1-555?style=flat-square)

<img src="assets/languages.svg" alt="Languages across my public repos" width="100%">

</td>
</tr>
</table>

## 🌐 Elsewhere
- **Problem solving:** 1,200+ problems across LeetCode, CodeChef, Codeforces and GeeksforGeeks, 53 contests ([Codolio profile](https://codolio.com/profile/Kushu_12))
- **LinkedIn:** [kushagra-tewari](https://www.linkedin.com/in/kushagra-tewari-536a92332)
- **Email:** kushagratewari.eng@gmail.com

<div align="center"><sub>Visuals are generated by <a href="scripts/make_assets.py"><code>scripts/make_assets.py</code></a> · no third-party image services</sub></div>
