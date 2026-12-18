# 🛡️ DataVigil AI

**Intelligent Data Quality Monitoring & Anomaly Detection Platform**

DataVigil AI is a Python-based data quality analysis platform that helps users inspect datasets, identify data-quality issues, detect unusual records using machine learning, and generate actionable recommendations.

## 🚀 Features

- **Data Profiling:** Analyze dataset structure, data types, missing values and statistical summaries.
- **Data Validation:** Identify missing values, duplicate records, empty columns, whitespace issues and infinite values.
- **Anomaly Detection:** Detect unusual records using the Isolation Forest algorithm.
- **Data Quality Score:** Generate a heuristic score based on detected data-quality issues.
- **Data Intelligence:** Provide rule-based findings and recommendations.
- **Interactive Dashboard:** Explore analysis results through a Streamlit interface.
- **Downloadable Reports:** Export anomaly, validation and insights reports.

## 🛠️ Technology Stack

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Plotly
- Isolation Forest

## 📂 Project Structure

```text
DataVigil-AI/
├── app.py
├── config/
├── modules/
├── utils/
├── assets/
├── data/
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation

```bash
git clone https://github.com/sairaj1616/DataVigil-AI.git
cd DataVigil-AI
pip install -r requirements.txt
```

## ▶️ Run Locally

```bash
streamlit run app.py
```

## 🌐 Live Demo

[Launch DataVigil AI](https://datasentinel-ai-f5jaunevgrbslrxnxh4cyc.streamlit.app/)

## 🧠 Anomaly Detection

DataVigil AI uses Isolation Forest, an unsupervised machine learning algorithm, to identify unusual records in numerical datasets.

## 📌 Project Status

Initial working version deployed using Streamlit Community Cloud.

## 👨‍💻 Developer

**Sairajesh V**

GitHub: [sairaj1616](https://github.com/sairaj1616)
