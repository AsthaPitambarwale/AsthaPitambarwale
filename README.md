<div align="center">

<img src="assets/header.svg#gh-dark-mode-only" alt="Astha Pitambarwale, AI/ML engineer header" width="100%"/>
<img src="assets/header-light.svg#gh-light-mode-only" alt="Astha Pitambarwale, AI/ML engineer header" width="100%"/>

<br/>

<a href="https://github.com/AsthaPitambarwale"><img src="https://img.shields.io/badge/GitHub-0c0e14?style=flat-square&logo=github&logoColor=f5a524"/></a>
<a href="https://www.linkedin.com/in/astha-pitambarwale-a32028316/"><img src="https://img.shields.io/badge/LinkedIn-0c0e14?style=flat-square&logo=linkedin&logoColor=f5a524"/></a>
<a href="https://ai-portfolio-ruddy-nu.vercel.app"><img src="https://img.shields.io/badge/Portfolio-0c0e14?style=flat-square&logo=vercel&logoColor=f5a524"/></a>
<a href="mailto:asthapitambarwale@gmail.com"><img src="https://img.shields.io/badge/Email-0c0e14?style=flat-square&logo=gmail&logoColor=f5a524"/></a>

</div>

---

### Lab Notes

> AI/ML/DL Engineer and Full Stack Developer from **Mumbai, India**, currently pursuing a **PGCP in Artificial Intelligence at C-DAC**. I turn messy datasets into models people can use, then keep checking that they still work.

### Research Snapshot

| Field | Entry |
| :-- | :-- |
| **Current hypothesis** | Smaller, well-tuned models can match large ones on narrow domain tasks |
| **Method** | Clean the data, run EDA, test a baseline, then iterate |
| **Motto** | *"Dream it. Code it. Build it."* |

<div align="center">
  <img src="assets/training-run.svg" alt="Animated training run: loss falls while validation accuracy rises" width="100%"/>
</div>

---

### Journey

```mermaid
timeline
    title Learning Journey: AI / ML / DL / GenAI
    section 2026 · Foundation
        Aug 2026 : Enrolled in PGCP in Artificial Intelligence at C-DAC
        Late 2026 : Built ML and DL projects, including clustering and analytics experiments
        Dec 2026 : Focused on neural networks, computer vision, and model deployment
    section 2027 · Planned
        Q1 2027 : Production ML pipelines with MLflow, Optuna, and Docker
        Q2 2027 : GenAI systems with RAG, vector search, and LLM evaluation
        Q3 2027 : Fine-tuning pretrained transformers with LoRA and PEFT
        Q4 2027 : Scalable model serving and monitoring in production
```

---

### Skills & Signals

<img align="right" width="46%" src="assets/neural.svg" alt="Animated neural network with signals moving through layers"/>

#### 🤖 AI / ML / DL

As an **ML Engineer**, I use **Python** as my core language to build, train, and evaluate models end to end.

I handle data preparation with **NumPy** and **Pandas**, build deep learning models in **PyTorch** and **TensorFlow / Keras**, and work on vision pipelines with **OpenCV**. I also use **Hugging Face** for pretrained models and **Jupyter** for experimentation.

<div align="center">

<img src="https://img.shields.io/badge/Python-0c0e14?style=flat-square&logo=python&logoColor=f5a524"/>
<img src="https://img.shields.io/badge/PyTorch-0c0e14?style=flat-square&logo=pytorch&logoColor=f5a524"/>
<img src="https://img.shields.io/badge/TensorFlow-0c0e14?style=flat-square&logo=tensorflow&logoColor=f5a524"/>
<img src="https://img.shields.io/badge/Keras-0c0e14?style=flat-square&logo=keras&logoColor=f5a524"/>
<img src="https://img.shields.io/badge/NumPy-0c0e14?style=flat-square&logo=numpy&logoColor=f5a524"/>
<img src="https://img.shields.io/badge/Pandas-0c0e14?style=flat-square&logo=pandas&logoColor=f5a524"/>
<img src="https://img.shields.io/badge/OpenCV-0c0e14?style=flat-square&logo=opencv&logoColor=f5a524"/>
<img src="https://img.shields.io/badge/Jupyter-0c0e14?style=flat-square&logo=jupyter&logoColor=f5a524"/>
<img src="https://img.shields.io/badge/Hugging_Face-0c0e14?style=flat-square&logo=huggingface&logoColor=f5a524"/>

</div>

<br clear="right"/>

<img align="left" width="46%" src="assets/loss-curve.svg" alt="Animated training and validation loss curves"/>

#### 📊 Classical ML & Evaluation

**Models:** Linear · Logistic · Ridge · Lasso · KNN · SVM · Decision Trees · Random Forest · Bagging · Boosting · AdaBoost

**Clustering & dimensionality reduction:** K-Means · DBSCAN · Hierarchical · PCA · t-SNE

**Metrics:** Accuracy · Precision · Recall · F1 · train / validation split

<br clear="left"/>

<img align="right" width="46%" src="assets/gradient-descent.svg" alt="A ball rolling down a 2D loss surface toward the minimum"/>

#### 🎯 Optimization & Shipping

Training uses **gradient descent** with learning-rate tuning and early stopping. Hyperparameters are searched with **Optuna**.

Finished models are served with **FastAPI** and **Streamlit**, containerized with **Docker**, and versioned with **Git**.

<br clear="right"/>

<img align="left" width="46%" src="assets/convolution.svg" alt="A 3x3 kernel sliding over a 5x5 input to build a feature map"/>

#### 👁️ Computer Vision & Deep Learning

I build **CNN architectures** that use convolution and feature extraction, with image pipelines built on **OpenCV**.

**Current focus:** neural network architectures and computer vision models.

<br clear="left"/>

---

## 🗺️ Featured Experiments

Each project below follows the same pipeline: **problem → approach → status**. Click any node in the map to open its repo.

```mermaid
flowchart LR
    subgraph DL["Deep Learning & Vision"]
        AS["AttenSight AI"]
    end
    subgraph ML["Machine Learning"]
        BD["BhavDrishti"]
        AM["Adverse Outcome Analytics"]
        SM["Spotify Mood Clustering"]
    end
    subgraph FS["Full Stack & LLM"]
        AP["AI Portfolio"]
    end
    click AS "https://github.com/AsthaPitambarwale/attensight-ai" _blank
    click AM "https://github.com/AsthaPitambarwale/adverse-outcome-analytics" _blank
    click SM "https://github.com/AsthaPitambarwale/spotify-mood-clustering" _blank
    click AP "https://github.com/AsthaPitambarwale/AI-portfolio" _blank
    classDef live fill:#0c0e14,stroke:#16a34a,color:#f2ead8
    classDef dev fill:#0c0e14,stroke:#d97706,color:#f2ead8
    classDef done fill:#0c0e14,stroke:#2dd4bf,color:#f2ead8
    class AS,AP live
    class BD dev
    class AM,SM done
```

#### 🧠 AttenSight AI

```text
PROBLEM   Monitor student attentiveness from visual input
APPROACH  Deep learning and computer vision
STATUS    Live on Streamlit · quantitative benchmarking ongoing
STACK     Python · Deep Learning · Computer Vision
```

<a href="https://github.com/AsthaPitambarwale/attensight-ai"><img src="https://img.shields.io/badge/SOURCE-GitHub-181717?style=flat-square&logo=github&logoColor=white"/></a>
<a href="https://attensight-ai.streamlit.app/"><img src="https://img.shields.io/badge/LIVE%20DEMO-Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white"/></a>

#### 🌾 BhavDrishti

```text
PROBLEM   Help farmers decide whether to store produce or sell it, and where
APPROACH  ML-based decision support: sell-or-preserve, timing, and market comparison
STATUS    In development
STACK     Python · Machine Learning · Data Analytics
```

<a href="#"><img src="https://img.shields.io/badge/SOURCE-COMING%20SOON-64748B?style=flat-square&logo=github&logoColor=white"/></a>
<a href="#"><img src="https://img.shields.io/badge/DEMO-COMING%20SOON-64748B?style=flat-square"/></a>

#### 🤖 AI Portfolio

```text
PROBLEM   Give recruiters one place to explore projects and ask questions
APPROACH  Full-stack app with database-backed, LLM-powered Q&A
STATUS    Live
STACK     React · FastAPI · SQLAlchemy · PostgreSQL / SQLite · OpenRouter
```

<a href="https://github.com/AsthaPitambarwale/AI-portfolio"><img src="https://img.shields.io/badge/SOURCE-GitHub-181717?style=flat-square&logo=github&logoColor=white"/></a>
<a href="https://ai-portfolio-ruddy-nu.vercel.app/"><img src="https://img.shields.io/badge/LIVE%20SITE-Vercel-000000?style=flat-square&logo=vercel&logoColor=white"/></a>

---

## 📚 Earlier Experiments

<details>
<summary><b>EXP-04 · Adverse Outcome Analytics</b> &nbsp;·&nbsp; Classification & predictive analytics</summary>

```text
PROBLEM   Identify patterns linked to adverse outcomes in structured data
METHOD    EDA → feature engineering → classification baseline → model comparison
METRICS   F1-score · ROC-AUC
TAKEAWAY  Which features most influence the predicted outcome
STACK     Python · Pandas · scikit-learn
```

<a href="https://github.com/AsthaPitambarwale/adverse-outcome-analytics"><img src="https://img.shields.io/badge/SOURCE-GitHub-181717?style=flat-square&logo=github&logoColor=white"/></a>

</details>

<details>
<summary><b>EXP-05 · Spotify Mood Clustering</b> &nbsp;·&nbsp; Unsupervised learning</summary>

```text
PROBLEM   Group songs into mood profiles without predefined labels
DATA      Spotify audio features: valence, energy, tempo, danceability
METHOD    Feature scaling → K-Means → DBSCAN → cluster profiling
METRICS   Silhouette score · cluster analysis
TAKEAWAY  How audio characteristics separate mood profiles
STACK     Python · Pandas · scikit-learn
```

<a href="https://github.com/AsthaPitambarwale/spotify-mood-clustering"><img src="https://img.shields.io/badge/SOURCE-GitHub-181717?style=flat-square&logo=github&logoColor=white"/></a>
<a href="https://spotify-mood-clustering.streamlit.app/"><img src="https://img.shields.io/badge/LIVE%20DEMO-Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white"/></a>

</details>

---

## ⚙️ Technology Arsenal

<div align="center">

**LANGUAGES & DATA**

<img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
<img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white"/>
<img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white"/>
<img src="https://img.shields.io/badge/SQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white"/>

**MACHINE LEARNING & DEEP LEARNING**

<img src="https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white"/>
<img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white"/>
<img src="https://img.shields.io/badge/TensorFlow-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white"/>
<img src="https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white"/>

**DEVELOPMENT & DEPLOYMENT**

<img src="https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB"/>
<img src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white"/>
<img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white"/>
<img src="https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white"/>
<img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white"/>

</div>

---

## 🧬 Experiment Protocol

<div align="center">

| Phase | What I do |
|:---:|:---|
| **01 · Understand** | Define the problem and inspect the data |
| **02 · Prepare** | Clean data and engineer useful features |
| **03 · Build** | Establish a baseline and train models |
| **04 · Evaluate** | Measure performance with suitable metrics |
| **05 · Improve** | Analyze errors, tune, and document learnings |

**Every experiment should be reproducible.**

</div>

- [ ] Dataset source and version
- [ ] Data preprocessing and feature engineering
- [ ] Model architecture and configuration
- [ ] Random seed and experimental setup
- [ ] Train / validation / test methodology
- [ ] Evaluation metrics and actual results
- [ ] Error analysis and limitations
- [ ] Possible improvements

> **Build → Experiment → Evaluate → Analyze → Improve.**

---

## 📊 GitHub Activity

<div align="center">

<img width="49%" src="assets/stats.svg" alt="GitHub contribution and repository statistics"/>
<img width="49%" src="assets/langs.svg" alt="Most used programming languages"/>

<br/><br/>

<img width="75%" src="https://streak-stats.demolab.com?user=AsthaPitambarwale&theme=react&hide_border=true" alt="GitHub contribution streak"/>

</div>

---

## 📡 Current Status

<div align="center">

| Signal | Current reading |
|:---|:---|
| 🟢 **Availability** | Open to ML / DL engineering roles and collaborations |
| 🧠 **Current focus** | Neural networks · computer vision · ML experiments |
| 🔭 **Next direction** | Better model optimization and practical AI systems |
| 🤝 **Collaboration** | Interested in meaningful AI / ML projects |

</div>

---

<div align="center">

### LET'S BUILD SOMETHING INTELLIGENT.

*Curiosity drives the experiment. Evidence shapes the result.*

<br/>

<a href="https://www.linkedin.com/in/astha-pitambarwale-a32028316/"><img src="https://img.shields.io/badge/CONNECT-LINKEDIN-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white"/></a>
<a href="mailto:asthapitambarwale@gmail.com"><img src="https://img.shields.io/badge/CONTACT-EMAIL-EA4335?style=for-the-badge&logo=gmail&logoColor=white"/></a>
<a href="https://github.com/AsthaPitambarwale"><img src="https://img.shields.io/badge/EXPLORE-GITHUB-181717?style=for-the-badge&logo=github&logoColor=white"/></a>

<br/><br/>

<img src="assets/footer.svg" alt="Animated signal line closing the experiment log" width="100%"/>

<sub>Experimenting with purpose · Learning through evidence · `v4.1`</sub>

</div>
