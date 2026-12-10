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
- 🧪 Six end-to-end ML projects: fraud-ring detection, LLM cascades, health claims, demand forecasting, incident investigation and recommendation. Each has seeds, confidence intervals and its negative results written down
- 🛡️ Learning **AI security** for LLM apps: prompt injection, unsafe model files, guardrails
- 🏆 Five hackathon builds with teams: ASHA Voice Copilot, TraceProof, Team NEXEN, MECH-AI, Dadi
- 💬 Ask me about: ML pipelines, RAG, streaming systems, model evaluation
- 🧮 Problem solving: 1,200+ problems across LeetCode, CodeChef, Codeforces and GeeksforGeeks, 53 contests ([Codolio profile](https://codolio.com/profile/Kushu_12)).
- 📫 Reach me at [kushagratewari.eng@gmail.com](mailto:kushagratewari.eng@gmail.com) or on [LinkedIn](https://www.linkedin.com/in/kushagra-tewari-536a92332). I'm looking for **AI/ML and software engineering internships**

## 🚀 Selected projects

<table>
<tr>
<td width="42%" valign="top"><a href="https://github.com/Kushagra514/ringbreaker"><img src="assets/repo_ringbreaker.svg" alt="ringbreaker" width="100%"></a></td>
<td width="58%" valign="top">

**Problem:** Spot mule accounts and money-laundering rings in a live stream of payments, within milliseconds.

**What I built:** Leakage-free graph features, a causal temporal GNN and LightGBM; a Kafka → Redis → FastAPI scoring service; ring mining with cycle search; SHAP reasons and an investigator console.

**Result:** ~10K transactions/s at 1.4 ms p50, streaming scores bit-identical to offline, 7.5x fewer items for an analyst to review.

`LightGBM` `PyTorch GNN` `Kafka API` `Redis` `FastAPI` `Docker`

</td>
</tr>
<tr>
<td colspan="2" align="center"><a href="https://github.com/Kushagra514/ringbreaker"><img src="assets/shot_ringbreaker.jpg" alt="Investigator console: a 77-transaction laundering cycle on IBM AMLworld" width="88%"></a><br><sub>Investigator console: a 77-transaction laundering cycle on IBM AMLworld</sub></td>
</tr>
<tr>
<td width="42%" valign="top"><a href="https://github.com/Kushagra514/downshift"><img src="assets/repo_downshift.svg" alt="downshift" width="100%"></a></td>
<td width="58%" valign="top">

**Problem:** Serve intent classification at small-model cost without losing the big model's accuracy.

**What I built:** A LoRA-tuned Qwen2.5-1.5B teacher, a 22M MiniLM student, and a Conformal Risk Control threshold that decides when to escalate, with a guaranteed error target; FastAPI service and drift tests.

**Result:** 93.8% accuracy at a 2–3% error target, matching the teacher while escalating only 11–19% of queries (5–8x fewer teacher FLOPs).

`Qwen2.5 + LoRA` `MiniLM` `conformal prediction` `FastAPI`

</td>
</tr>
<tr>
<td colspan="2" align="center"><a href="https://github.com/Kushagra514/downshift"><img src="assets/shot_downshift.svg" alt="How the cascade routes a query between the student and the teacher" width="88%"></a><br><sub>How the cascade routes a query between the student and the teacher</sub></td>
</tr>
<tr>
<td width="42%" valign="top"><img src="assets/repo_claimsight.svg" alt="claimsight" width="100%"></td>
<td width="58%" valign="top">

**Problem:** Decide cashless health-insurance claims within IRDAI's 1-hour rule, from scanned hospital bills.

**What I built:** OCR plus a learned layout transformer to read bills, SapBERT to map diagnoses to ICD-10, and a deterministic policy engine where every deducted rupee cites its clause; a local 7B model drafts rules from policy PDFs.

**Result:** 90% of clean and 56% of scanned bills paid within 1%; drafted rules 24/24 correct on Go Digit's wording. In progress; private repo, happy to walk through it.

`RapidOCR` `layout transformer` `SapBERT` `local LLM` `rules engine`

</td>
</tr>
<tr>
<td colspan="2" align="center"><img src="assets/shot_claimsight.png" alt="Line items from a synthetic hospital bill generated by ClaimForge, the kind of document the pipeline reads" width="88%"><br><sub>Line items from a synthetic hospital bill generated by ClaimForge, the kind of document the pipeline reads</sub></td>
</tr>
<tr>
<td width="42%" valign="top"><a href="https://github.com/Kushagra514/freshcast"><img src="assets/repo_freshcast.svg" alt="freshcast" width="100%"></a></td>
<td width="58%" valign="top">

**Problem:** Order perishables for 10-minute grocery stores when sell-outs hide true demand.

**What I built:** Recovered demand during stockouts, a LightGBM / N-HiTS / Chronos-2 forecast blend with conformal ranges, cost-tuned order levels, a capacity-aware integer program and a FIFO expiry simulator; Dagster, MLflow, FastAPI and a Streamlit planner.

**Result:** 28.4% WAPE vs 39.0% for a seasonal naive forecast; +57% profit vs a heuristic at 1-day shelf life.

`LightGBM` `N-HiTS` `Chronos-2` `MIP` `Dagster` `Streamlit`

</td>
</tr>
<tr>
<td colspan="2" align="center"><a href="https://github.com/Kushagra514/freshcast"><img src="assets/shot_freshcast.jpg" alt="Planner dashboard: 7-day forecast bands and order-up-to levels for one store and product" width="88%"></a><br><sub>Planner dashboard: 7-day forecast bands and order-up-to levels for one store and product</sub></td>
</tr>
<tr>
<td width="42%" valign="top"><img src="assets/repo_traceproof.svg" alt="traceproof" width="100%"></td>
<td width="58%" valign="top">

**Problem:** Tell the on-call engineer which Kubernetes microservice broke, and prove it.

**What I built:** Read-only collectors (kubectl, logs, Jaeger traces, change history), log narrowing and redaction, Gemini proposing checks from a fixed list, deterministic checks that set every label, and a dry-run rollback a human must approve; React Incident Room. Built with a team at CODERED'26.

**Result:** Blind test on 96 faults written by someone who never saw the code: 0 wrong services named, 1 false alarm, 0 decoys followed. Private repo.

`Python` `FastAPI` `Gemini` `Kubernetes` `Jaeger` `React`

</td>
</tr>
<tr>
<td colspan="2" align="center"><img src="assets/shot_traceproof.jpg" alt="Incident Room: cartservice named as the root cause, with the evidence, the config diff and an approved rollback" width="88%"><br><sub>Incident Room: cartservice named as the root cause, with the evidence, the config diff and an approved rollback</sub></td>
</tr>
<tr>
<td width="42%" valign="top"><a href="https://github.com/Kushagra514/encore"><img src="assets/repo_encore.svg" alt="encore" width="100%"></a></td>
<td width="58%" valign="top">

**Problem:** Recommend the next track from 46M real listening events on Yandex Music.

**What I built:** A strict global temporal split matching the dataset's benchmark; popularity, recency replay, ALS, EASE and SASRec, with several seeds and confidence intervals.

**Result:** Our SASRec reaches NDCG@10 0.137, vs 0.075 for SASRec in the Yambda paper; a simple recency replay still leads at 0.211.

`ALS` `EASE` `SASRec` `PyTorch`

</td>
</tr>
<tr>
<td colspan="2" align="center"><a href="https://github.com/Kushagra514/encore"><img src="assets/shot_encore.png" alt="NDCG@10 on the listen+ test day for each model" width="88%"></a><br><sub>NDCG@10 on the listen+ test day for each model</sub></td>
</tr>
</table>

## 🛠️ Tech stack

<div align="center">

<img src="https://skillicons.dev/icons?i=py,pytorch,sklearn,cpp,c,java,js,ts,fastapi,docker,redis,kafka,prometheus,linux,git,ros&perline=8" alt="Skills: Python, PyTorch, scikit-learn, C++, C, Java, JavaScript, TypeScript, FastAPI, Docker, Redis, Kafka, Prometheus, Linux, Git, ROS">

</div>

Also: LightGBM, graph neural networks, LoRA/QLoRA (PEFT), conformal prediction, Hugging Face Transformers, FAISS, Sentence Transformers, OCR (RapidOCR), Dagster, MLflow, Redpanda (Kafka API), SQL.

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

