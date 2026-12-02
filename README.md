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

### Experiment Log

> Each experiment records the problem, data, method, result, and takeaway, so every claim can be checked against the repo.

**Tracking now:** neural network architectures · computer vision · efficient model tuning · evaluation of ML models

<details open>
<summary><b>EXP-01 · Spotify Mood Clustering</b> &nbsp; 🟢 Public &nbsp; <code>ML · Unsupervised</code></summary>

| | |
| :-- | :-- |
| **Problem** | Group songs into mood profiles without labels |
| **Data** | Spotify audio features: valence, energy, tempo, danceability |
| **Method** | Feature scaling → K-Means and DBSCAN → cluster profiling |
| **Result** | Silhouette score `YOUR SCORE` at `k = YOUR K` |
| **Takeaway** | `YOUR INSIGHT`, e.g. which features separate the moods most clearly |
| **Stack** | `Python` · scikit-learn · Pandas |
| **Repo** | [spotify-mood-clustering](https://github.com/AsthaPitambarwale/spotify-mood-clustering) |

</details>

<details>
<summary><b>EXP-02 · Adverse Outcome Analytics</b> &nbsp; 🟢 Public &nbsp; <code>ML · Classification</code></summary>

| | |
| :-- | :-- |
| **Problem** | Surface patterns linked to adverse outcomes in structured records |
| **Data** | `YOUR DATASET NAME` · `YOUR ROW COUNT` records |
| **Method** | EDA → feature engineering → classification baseline → model comparison |
| **Result** | Best model `YOUR MODEL` · F1 `YOUR SCORE` · ROC-AUC `YOUR SCORE` |
| **Takeaway** | `YOUR INSIGHT`, e.g. which features drove the predictions |
| **Stack** | `Python` · scikit-learn · Pandas |
| **Repo** | [adverse-outcome-analytics](https://github.com/AsthaPitambarwale/adverse-outcome-analytics) |

</details>

<details>
<summary><b>EXP-03 · AI-Powered CSV Importer</b> &nbsp; 🟢 Shipped &nbsp; <code>AI · Data Pipelines</code></summary>

| | |
| :-- | :-- |
| **Problem** | Manual cleaning of messy CSV files takes too long |
| **Method** | Automated schema inference and type detection on uploaded files |
| **Result** | `YOUR RESULT`, e.g. columns mapped correctly on `YOUR TEST FILES` |
| **Stack** | `TypeScript` |
| **Repo** | [AI-powered-CSV-Importer](https://github.com/AsthaPitambarwale/AI-powered-CSV-Importer) |

</details>

<details>
<summary><b>EXP-04 · AI-Enhanced Article Processing</b> &nbsp; 🟢 Shipped &nbsp; <code>NLP · Text Classification</code></summary>

| | |
| :-- | :-- |
| **Problem** | Organizing a growing article library by hand does not scale |
| **Method** | Text classification and tagging on article content |
| **Result** | Pending. Evaluation on a held-out set is the next milestone |
| **Stack** | `Blade` |
| **Repo** | [AI-Enhanced-Article-Processing-System](https://github.com/AsthaPitambarwale/AI-Enhanced-Article-Processing-System) |

</details>

<details>
<summary><b>EXP-05 · AI Portfolio</b> &nbsp; 🟢 Live &nbsp; <code>Web · Showcase</code></summary>

| | |
| :-- | :-- |
| **Problem** | Show projects and learning progress in one place |
| **Method** | Static site built with HTML, CSS, and JavaScript |
| **Result** | Live and linked from this profile |
| **Stack** | `HTML` · `CSS` · `JavaScript` |
| **Links** | [Repo](https://github.com/AsthaPitambarwale/AI-portfolio) · [Live demo](https://ai-portfolio-ruddy-nu.vercel.app) |

</details>

> **Reproducibility rule:** every experiment uses a fixed random seed, a train / validation / test split, and a saved config, so results can be rerun.

---

### Live Stats

<div align="center">

<img width="49%" src="assets/stats.svg" alt="GitHub stats: contributions, stars, and commits"/>
<img width="49%" src="assets/langs.svg" alt="Top languages used across repositories"/>

<br/><br/>

<img width="75%" src="https://streak-stats.demolab.com?user=AsthaPitambarwale&theme=react&hide_border=true" alt="GitHub contribution streak"/>

</div>
---

### Status Report

| Signal | Reading |
| :-- | :-- |
| **Availability** | 🟢 Open to ML / DL engineering roles and collaborations |
| **Current run** | Clustering and analytics experiments on real-world datasets |
| **Next experiment** | A smaller, well-tuned model for a narrow domain task |
| **Best way to reach me** | LinkedIn or email, listed below |

<div align="center">

> **Open a ticket** if you're working on something with ML or DL. I reply to every serious one.

<a href="https://www.linkedin.com/in/astha-pitambarwale-a32028316/"><img src="https://img.shields.io/badge/Message_on-LinkedIn-f5a524?style=for-the-badge&labelColor=0c0e14"/></a>
<a href="mailto:asthapitambarwale@gmail.com"><img src="https://img.shields.io/badge/Send_an-Email-f5a524?style=for-the-badge&labelColor=0c0e14"/></a>

<br/><br/>

<img src="assets/footer.svg" alt="Animated signal line with a blinking cursor, closing the experiment log" width="100%"/>

<sub>Experiment closed · results reproducible · `v3.2`</sub>

</div>
