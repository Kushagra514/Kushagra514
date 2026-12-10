<div align="center">

<img src="assets/header.svg" alt="Kushagra Tewari: ML systems, AI security, robotics" width="100%">

<a href="https://github.com/Kushagra514"><img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=24&duration=3200&pause=900&color=58A6FF&center=true&vCenter=true&width=760&height=50&lines=I+build+ML+systems+end+to+end;Fraud+rings+%C2%B7+LLM+cascades+%C2%B7+demand+forecasting;Now%3A+document+AI+for+health-insurance+claims;Honest+numbers%2C+seeds+and+confidence+intervals;Open+to+AI%2FML+internships" alt="Typing animation"></a>

[![LinkedIn](https://img.shields.io/badge/LinkedIn-kushagra--tewari-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/kushagra-tewari-536a92332)
[![Email](https://img.shields.io/badge/Email-kushagratewari.eng%40gmail.com-EA4335?style=for-the-badge&logo=gmail&logoColor=white)](mailto:kushagratewari.eng@gmail.com)
[![Codolio](https://img.shields.io/badge/Codolio-Kushu__12-58a6ff?style=for-the-badge&labelColor=161b22)](https://codolio.com/profile/Kushu_12)
![Profile views](https://komarev.com/ghpvc/?username=Kushagra514&style=for-the-badge&color=8957e5&label=profile+views)

</div>

## 👋 About me

- 🎓 B.E. student in **Robotics & Artificial Intelligence** at Dayanand Sagar College of Engineering, Bengaluru (2024–2028)
- 🔭 Building **ClaimSight**: cashless health-claim decisions within IRDAI's 1-hour rule, with document AI and a policy-as-code engine
- 🧪 Five end-to-end ML projects shipped: fraud-ring detection, LLM cascades, recommendation, forecasting and claims. Each has seeds, confidence intervals and its negative results written down
- 🛡️ Learning **AI security** for LLM apps: prompt injection, unsafe model files, guardrails
- 🏆 Five hackathon builds with teams: ASHA Voice Copilot, TraceProof, Team NEXEN, MECH-AI, Dadi
- 💬 Ask me about: ML pipelines, RAG, streaming systems, model evaluation
- 🧮 Problem solving: 1,200+ problems across LeetCode, CodeChef, Codeforces and GeeksforGeeks, 53 contests ([Codolio profile](https://codolio.com/profile/Kushu_12)).
- 📫 Reach me at [kushagratewari.eng@gmail.com](mailto:kushagratewari.eng@gmail.com) or on [LinkedIn](https://www.linkedin.com/in/kushagra-tewari-536a92332). I'm looking for **AI/ML and software engineering internships**

## 🚀 Selected projects

<table>
<tr>
<td width="42%" valign="top"><a href="https://github.com/Kushagra514/ringbreaker"><img src="assets/repo_ringbreaker.svg" alt="RingBreaker: real-time laundering-ring detection" width="100%"></a></td>
<td width="58%" valign="top">

**Problem:** Spot mule accounts and money-laundering rings in a live stream of payments, within milliseconds.

**What I built:** Leakage-free graph features, a causal temporal GNN and LightGBM; a Kafka → Redis → FastAPI scoring service; ring mining with cycle search; SHAP reasons and an investigator console.

**Result:** ~10K transactions/s at 1.4 ms p50, streaming scores bit-identical to offline, 7.5x fewer items for an analyst to review.

`LightGBM` `PyTorch GNN` `Kafka API` `Redis` `FastAPI` `Docker`

</td>
</tr>
<tr>
<td width="42%" valign="top"><a href="https://github.com/Kushagra514/downshift"><img src="assets/repo_downshift.svg" alt="Downshift: LLM distillation and conformal cascade" width="100%"></a></td>
<td width="58%" valign="top">

**Problem:** Serve intent classification at small-model cost without losing the big model's accuracy.

**What I built:** A LoRA-tuned Qwen2.5-1.5B teacher, a 22M MiniLM student, and a Conformal Risk Control threshold that decides when to escalate, with a guaranteed error target; FastAPI service and drift tests.

**Result:** 93.8% accuracy at a 2–3% error target, matching the teacher while escalating only 11–19% of queries (5–8x fewer teacher FLOPs).

`Qwen2.5 + LoRA` `MiniLM` `conformal prediction` `FastAPI`

</td>
</tr>
<tr>
<td width="42%" valign="top"><img src="assets/repo_claimsight.svg" alt="ClaimSight: cashless health-claim decisions (private repo)" width="100%"></td>
<td width="58%" valign="top">

**Problem:** Decide cashless health-insurance claims within IRDAI's 1-hour rule, from scanned hospital bills.

**What I built:** OCR plus a learned layout transformer to read bills, SapBERT to map diagnoses to ICD-10, and a deterministic policy engine where every deducted rupee cites its clause; a local 7B model drafts rules from policy PDFs.

**Result:** 90% of clean and 56% of scanned bills paid within 1%; drafted rules 24/24 correct on Go Digit's wording. In progress; private repo, happy to walk through it.

`RapidOCR` `layout transformer` `SapBERT` `local LLM` `rules engine`

</td>
</tr>
<tr>
<td width="42%" valign="top"><a href="https://github.com/Kushagra514/freshcast"><img src="assets/repo_freshcast.svg" alt="FreshCast: stock ordering for dark stores" width="100%"></a></td>
<td width="58%" valign="top">

**Problem:** Order perishables for 10-minute grocery stores when sell-outs hide true demand.

**What I built:** Recovered demand during stockouts, a LightGBM / N-HiTS / Chronos-2 forecast blend with conformal ranges, cost-tuned order levels, a capacity-aware integer program and a FIFO expiry simulator; Dagster, MLflow and FastAPI.

**Result:** 28.4% WAPE vs 39.0% for a seasonal naive forecast; +57% profit vs a heuristic at 1-day shelf life.

`LightGBM` `N-HiTS` `Chronos-2` `MIP` `Dagster` `MLflow`

</td>
</tr>
<tr>
<td width="42%" valign="top"><a href="https://github.com/Kushagra514/encore"><img src="assets/repo_encore.svg" alt="Encore: next-track recommendation on Yambda-50M" width="100%"></a></td>
<td width="58%" valign="top">

**Problem:** Recommend the next track from 46M real listening events on Yandex Music.

**What I built:** A strict global temporal split matching the dataset's benchmark; popularity, recency replay, ALS, EASE and SASRec, with several seeds and confidence intervals.

**Result:** Baselines match the paper; a simple recency-replay baseline (NDCG@10 0.211) still beats SASRec (0.137), and the README explains why.

`ALS` `EASE` `SASRec` `PyTorch`

</td>
</tr>
</table>

<details>
<summary><b>🏆 Hackathon builds</b></summary>
<br>

<table>
<tr>
<td width="33%" valign="top"><a href="https://github.com/Kaushik142006/ASHA-Voice-Copilot"><img src="assets/repo_asha.svg" alt="ASHA-Voice-Copilot" width="100%"></a></td>
<td width="33%" valign="top"><a href="https://github.com/Kushagra514/Mech-v3"><img src="assets/repo_mechai.svg" alt="MECH-AI" width="100%"></a></td>
<td width="33%" valign="top"><a href="https://github.com/BharathM-20/Ajji-Dadi"><img src="assets/repo_dadi.svg" alt="Dadi" width="100%"></a></td>
</tr>
</table>

</details>

## 🛠️ Tech stack

<div align="center">

<img src="https://skillicons.dev/icons?i=py,pytorch,sklearn,cpp,c,java,js,ts,fastapi,docker,redis,kafka,prometheus,linux,git,ros&perline=8" alt="Skills: Python, PyTorch, scikit-learn, C++, C, Java, JavaScript, TypeScript, FastAPI, Docker, Redis, Kafka, Prometheus, Linux, Git, ROS">

</div>

Also: LightGBM, graph neural networks, LoRA/QLoRA (PEFT), conformal prediction, Hugging Face Transformers, FAISS, Sentence Transformers, OCR (RapidOCR), Dagster, MLflow, Redpanda (Kafka API), SQL.

## 🧭 Now building
- **ClaimSight:** fraud, waste and abuse scoring, a decision router tested against the 1-hour deadline, and prompt-injection and PII-redaction tests
- **AI security:** working toward contributions to open-source tools for unsafe model files and prompt injection

## 🛡️ AI security
I'm learning how LLM apps get attacked and defended: prompt injection, unsafe model files and guardrails. I study through papers and open-source security tools, and I'm working toward contributing to them.

## 🏅 Milestones
<img src="assets/trophies.svg" alt="Milestones: commits, hackathons, contests, problems solved, longest streak, public repos" width="100%">

## 📊 GitHub stats

<table>
<tr>
<td width="50%" valign="top"><img src="assets/stats.svg" alt="GitHub stats" width="100%"></td>
<td width="50%" valign="top"><img src="assets/languages.svg" alt="Language mix" width="100%"></td>
</tr>
</table>

<div align="center">

<img src="https://streak-stats.demolab.com?user=Kushagra514&hide_border=false&background=161b22&border=30363d&stroke=30363d&ring=58a6ff&fire=f0883e&currStreakNum=e6edf3&sideNums=e6edf3&currStreakLabel=58a6ff&sideLabels=8b949e&dates=8b949e" alt="GitHub streak">

</div>

<img src="assets/heatmap.svg" alt="Contribution map, last 12 months" width="100%">

<img src="assets/activity.svg" alt="Weekly contribution activity" width="100%">

<img src="https://raw.githubusercontent.com/Kushagra514/Kushagra514/output/github-snake.svg" alt="Contribution snake" width="100%">

<img src="assets/footer.svg" alt="Thanks for stopping by" width="100%">

