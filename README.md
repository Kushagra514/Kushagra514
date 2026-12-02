# Hi, I'm Kushagra Tewari

B.E. student in **Robotics & Artificial Intelligence** at Dayanand Sagar College of Engineering, Bengaluru (2024–2028). I build ML, LLM and RAG systems in Python and PyTorch, and I'm looking for **AI/ML and software engineering internships**.

I'm currently digging into **LLM security**: prompt injection, guardrails, and how to measure hallucination and retrieval quality in RAG systems.

## Experience

- **ROS and Simulation Intern, Spaceborn** (Oct 2026 – present, remote).
  - Monarch robot simulation: natural walking, obstacle avoidance and sorting on a Unitree H1 humanoid in simulation.
  - DERYK Beyond Intelligence trajectory prediction: built a reproducible evaluation pipeline across three datasets (simulator, nuScenes mini, CDrone), with a shared data format and exporters and leakage-safe temporal windows. Benchmarked a constant-velocity baseline against a residual MLP and a graph neural network; the baseline won on every dataset and horizon, so no learned model was promoted. Private repo; happy to walk through it.
- **Founding Team Member, Vyavahaar** (Oct 2026 – present, remote). Voice-first Android app and FastAPI backend for senior citizens, with Hindi and English voice commands, a one-tap 112 SOS button, and CI. [Code](https://github.com/Kushagra514/Vyavahaar)
- **AI/ML Intern, LettrBlack** (Nov 2025 – Feb 2026, remote). Explored the team's AI/ML work as a beginner, learning the tools and workflow.

## Featured project

### [ASHA Voice Copilot](https://github.com/Kaushik142006/ASHA-Voice-Copilot) (team project, 57 of my commits as top contributor)
A voice-first assistant for ASHA community health workers recording pregnancy home visits. She speaks the visit in Hindi, Marathi, Kannada, Tamil or English, confirms the readings, and deterministic rules flag the visit as Normal, Refer or Urgent. Refer and Urgent visits reach the supervising ANM's dashboard right away, and Telegram when configured. It flags only and does not diagnose; it is a hackathon prototype built on fictional data.

- Risk levels always come from a rule engine. AI services only turn speech into text, text into fields, and questions into search filters.
- Offline-first: drafts and confirmed visits are stored in IndexedDB and uploaded later without creating duplicates.
- 334 automated tests, CI with a keyless Docker smoke test, and a one-command `docker compose up` demo.
- Stack: TypeScript, Docker, Gnani speech, Sarvam AI, Supabase, Telegram.

## More projects

| Project | What it is | Stack |
|---|---|---|
| [Team NEXEN: rainfall post-processing (SIH 2026)](https://team-nexe.onrender.com/) | Smart India Hackathon system that classifies the daily weather regime, then routes each forecast to a matching bias-correction model. 928K+ grid-day rows over 109 districts, chronological split with no leakage, 92.87% regime-classifier accuracy on the held-out test set. Live dashboard is a historical backtest, not an operational system. | Python, LightGBM |
| [ResNet vs Plain CNNs from scratch](https://github.com/Kushagra514/Resnet-from-scratch-He-et-al.-2016-CVPR-) | Reproducing the degradation problem from He et al. (2016) on CIFAR-10 at depths 20, 32 and 50, with ablations and write-ups. Shorter training than the paper, so absolute accuracy is lower. | PyTorch |
| [RAG + Tool-Using AI Agent](https://github.com/Kushagra514/RAG-Tool-using-AI-Agent-from-scratch) | PDF ingestion, chunking and FAISS vector search, with LLM function calling over document search, web search and a calculator. Has short-term and semantic long-term memory. CLI only, no reranking or evaluation yet. | Python, FAISS, Sentence Transformers, Groq |
| [Resume-JD Matcher (QLoRA)](https://github.com/Kushagra514/fine_tuning) | Phi-2 (2.7B) fine-tuned with 4-bit QLoRA on 400 synthetic resume-job pairs. Scores are against synthetic references, so real-world accuracy is untested. | PEFT/TRL, bitsandbytes, ROUGE, BERTScore |
| [Prompt-injection work on a RAG pipeline](https://github.com/Kushagra514/rag-pipeline-extension) | A fork I'm extending to study how guardrails and answer evaluation handle prompt injection and ungrounded answers. | FastAPI, FAISS, RAGAS |

Smaller learning projects: [backpropagation from scratch](https://github.com/Kushagra514/Backpropagation-from-scratch-Rumelhart-Hinton-Williams-1986-) (hand-derived gradients, checked against PyTorch autograd), a [GridWorld environment](https://github.com/Kushagra514/RL-grid-world-DQN) that I'm building toward a from-scratch DQN (in progress), and a [ROS 2 learning log](https://github.com/Kushagra514/Ros-Implementations) (URDF, RViz, custom nodes, lidar).

## Skills

- **Languages:** Python, C++, Java, C, JavaScript, SQL
- **ML / DL:** PyTorch, scikit-learn, CNNs, LLM fine-tuning (QLoRA, Hugging Face PEFT/TRL)
- **GenAI / retrieval:** RAG, FAISS, Sentence Transformers, embeddings, LLM evaluation (ROUGE, BERTScore, RAGAS)
- **Tools:** FastAPI, Docker, REST APIs, Linux, Git, ROS 2

## Elsewhere

- Problem solving: 1,200+ problems across LeetCode, CodeChef, Codeforces and GeeksforGeeks, 53 contests ([Codolio profile](https://codolio.com/profile/Kushu_12))
- LinkedIn: [kushagra-tewari](https://www.linkedin.com/in/kushagra-tewari-536a92332)
- Email: kushagratewari.eng@gmail.com
