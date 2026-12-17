# 🛡️ DataSentinel AI

### Intelligent Data Quality & Anomaly Detection Platform

DataSentinel AI is a Python-based data quality monitoring platform designed to analyze datasets, identify data-quality issues, detect unusual records using machine learning, and generate actionable recommendations.

## 🚀 Features

- **Dataset Upload:** Supports CSV and Excel datasets.
- **Data Profiling:** Analyzes columns, data types, missing values and statistical summaries.
- **Data Validation:** Detects missing values, duplicate records, empty columns, whitespace issues and infinite values.
- **Anomaly Detection:** Uses Isolation Forest for unsupervised anomaly detection.
- **Data Quality Scoring:** Calculates a heuristic data quality score.
- **AI Insights:** Generates rule-based explanations and recommendations.
- **Interactive Dashboard:** Visualizes dataset statistics and analysis results.
- **Report Export:** Downloads anomaly, validation and insight reports as CSV files.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Frontend | Streamlit |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Visualization | Plotly |
| File Handling | Openpyxl, xlrd |

## 📁 Project Structure

```text
DataSentinel-AI/
├── app.py
├── config/
├── modules/
├── utils/
├── data/
├── assets/
├── requirements.txt
└── README.md
```

## ⚙️ Installation

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate into the project:

```bash
cd DataSentinel-AI
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the environment:

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Run the application:

```bash
streamlit run app.py
```

## 📊 How It Works

1. Upload a CSV or Excel dataset.
2. Generate a dataset profile.
3. Identify data-quality issues.
4. Detect anomalies using Isolation Forest.
5. Calculate a data quality score.
6. Review explanations and recommendations.
7. Download analysis reports.

## 🔮 Future Enhancements

- Automated data cleaning.
- Multiple anomaly detection algorithms.
- Generative AI data analyst assistant.
- Explainable AI integration.
- Data drift monitoring.
- Database connectivity and REST API.
- Cloud deployment.

## 👨‍💻 Project Status

Initial working version – under development.

## 📄 License

This project is available for educational and portfolio purposes.