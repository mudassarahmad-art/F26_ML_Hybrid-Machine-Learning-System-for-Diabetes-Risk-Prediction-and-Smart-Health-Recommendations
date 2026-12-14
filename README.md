 <div align="center">

# 🩺 Hybrid Machine Learning System for Diabetes Risk Prediction
### and Smart Health Recommendations

**A Hybrid Machine Learning and Rule-Based System for Diabetes Risk Estimation**

An educational healthcare-related project combining classification algorithms with a rule-based recommendation system, integrated into a Flask web application.

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=flat-square&logo=python&logoColor=white)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
![Flask](https://img.shields.io/badge/Backend-Flask-000000?style=flat-square&logo=flask&logoColor=white)
![Status](https://img.shields.io/badge/Project-Completed-success?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-blue?style=flat-square)

**4th Semester | BS Data Science | Superior University Lahore**

[Overview](#-overview) · [Features](#-features) · [Workflow](#-system-workflow) · [Model Results](#-model-performance) · [Installation](#-project-setup) · [Team](#-project-team)

</div>

---

> [!IMPORTANT]
> **Educational Purpose Only:** This system estimates diabetes risk using Machine Learning. It does not diagnose diabetes, prescribe medication, or replace laboratory testing and professional medical advice.

## 📌 Overview

Diabetes risk can be associated with several health indicators, including glucose levels, BMI, blood pressure, and age.

This project develops a Hybrid Machine Learning System that estimates the likelihood of diabetes using health-related input features.

The system combines two main components:

- **Machine Learning Prediction:** Uses trained classification algorithms to estimate diabetes risk.
- **Rule-Based Recommendations:** Generates general health guidance using predefined conditions and prediction results.

A Flask-based web application provides an interface for entering health information and viewing the prediction and recommendations.

### 🎯 Project Objectives

- Explore and preprocess a healthcare-related dataset.
- Apply Machine Learning classification algorithms.
- Train, tune, and compare multiple models.
- Evaluate models using standard classification metrics.
- Select and save the best-performing model.
- Integrate Machine Learning into a web application.
- Develop a rule-based recommendation system.

## ✨ Features

| Feature | Description |
|---|---|
| 🧹 Data Preprocessing | Dataset cleaning, inspection, and feature preparation. |
| 📊 Exploratory Data Analysis | Feature distributions and dataset analysis. |
| 🤖 Multiple ML Models | SVM, Random Forest, and KNN classification. |
| ⚙️ Model Tuning | Hyperparameter tuning for model comparison. |
| 📈 Model Evaluation | Accuracy, precision, recall, and F1-score. |
| 🏆 Model Selection | Selection of Tuned Random Forest. |
| 🌐 Flask Web Application | Interface for entering health indicators. |
| 💡 Smart Recommendations | Rule-based general health guidance. |
| ⚠️ Safety Information | Medical limitations and safety messaging. |

## 🧠 Hybrid System Architecture

The system combines Machine Learning predictions with predefined recommendation rules.

### 1. Machine Learning Component

Three classification algorithms were trained, tuned, and evaluated:

- Support Vector Machine (SVM)
- Random Forest
- K-Nearest Neighbors (KNN)

After comparing their evaluation metrics, Tuned Random Forest was selected as the final model.

### 2. Rule-Based Recommendation Component

The recommendation module uses predefined conditions to generate general health guidance.

It works alongside the Machine Learning component and provides recommendations based on relevant health indicators and prediction results.

These recommendations are educational and are not medical treatment instructions.

## 🔄 System Workflow

```mermaid
flowchart TD
    A["📥 Healthcare Dataset"] --> B["🔍 Data Exploration"]
    B --> C["🧹 Data Preprocessing"]
    C --> D["✂️ Train-Test Split"]
    D --> E["🤖 Model Training"]
    E --> F["SVM | Random Forest | KNN"]
    F --> G["⚙️ Model Tuning"]
    G --> H["📊 Model Evaluation"]
    H --> I["🏆 Best Model Selection"]
    I --> J["💾 Trained Model"]
    J --> K["🌐 Flask Application"]
    K --> L["👤 User Health Inputs"]
    L --> M["🔮 Risk Prediction"]
    M --> N["💡 Rule-Based Recommendations"]
    N --> O["📋 Display Results"]
```

## 📊 Model Performance

Three tuned Machine Learning models were compared using four standard classification metrics.

| Model | Accuracy | Precision | Recall | F1-Score |
|---|---:|---:|---:|---:|
| 🏆 **Random Forest (Tuned)** | **74.42%** | 72.70% | **79.54%** | **75.97%** |
| SVM (Tuned) | 74.38% | **73.42%** | 77.75% | 75.52% |
| KNN (Tuned) | 72.47% | 71.33% | 76.65% | 73.89% |

### 🏆 Selected Model: Random Forest (Tuned)

Random Forest was selected because it achieved the highest accuracy, recall, and F1-score among the evaluated models.

| Metric | Performance |
|---|---:|
| Accuracy | 74.42% |
| Precision | 72.70% |
| Recall | 79.54% |
| F1-Score | 75.97% |

**Why Random Forest?**

- Highest overall accuracy among the tested models.
- Highest recall for identifying positive cases in the evaluation dataset.
- Highest F1-score, providing the strongest balance between precision and recall.

*Note: These results represent performance on the project's evaluation dataset and do not establish clinical diagnostic accuracy.*

## 📖 Evaluation Metrics

| Metric | Explanation |
|---|---|
| **Accuracy** | Percentage of total predictions that are correct. |
| **Precision** | Percentage of predicted positive cases that are actually positive. |
| **Recall** | Percentage of actual positive cases correctly identified. |
| **F1-Score** | Harmonic mean of precision and recall. |

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| pandas | Data manipulation |
| NumPy | Numerical operations |
| scikit-learn | Machine Learning and model evaluation |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Flask | Web application backend |
| HTML | Frontend structure |
| CSS | Frontend styling |

## 📂 Project Structure

The following structure reflects the files currently present in the GitHub repository, along with the Flask application components that are being added.

```text
F26_ML_Hybrid-Machine-Learning-System-for-Diabetes-Risk-Prediction-and-Smart-Health-Recommendations/
│
├── Diabetes Disease Prediction. & Smart Health Recommendations.ipynb
│
├── Diabetes_Prediction_Project_Proposal_Redesigned.docx
│
├── EDA+Data-preprocessing+model-training.ipynb
│
├── Final ipynb Notebook Project.ipynb
│
├── SVM and KNN.ipny .ipynb
│
├── diabetes_model.ipynb
│
├── dataset.csv
│
├── diabetes_binary_5050split_health_indicators_BRFSS2015.csv
│
├── app.py                         
│
├── templates/                     
│
├── static/                        
│
├── requirements.txt               
│
└── README.md
```

## 🚀 Project Setup

### Prerequisites

- Python 3.9 or above
- Jupyter Notebook or Google Colab
- Git
- Web browser

### 1. Clone the Repository

```bash
git clone https://github.com/mudassarahmad-art/F26_ML_Hybrid-Machine-Learning-System-for-Diabetes-Risk-Prediction-and-Smart-Health-Recommendations.git

cd F26_ML_Hybrid-Machine-Learning-System-for-Diabetes-Risk-Prediction-and-Smart-Health-Recommendations
```

### 2. Open the Notebooks

Open the project notebooks using Jupyter Notebook or Google Colab to explore the dataset, preprocessing steps, model training, and evaluation.

### 3. Install Dependencies

Install the required libraries in your Python environment:

```bash
pip install pandas numpy scikit-learn matplotlib seaborn flask
```

### 4. Run the Web Application

After the Flask application files have been uploaded:

```bash
python app.py
```

Open the application in your browser:

```text
http://127.0.0.1:5000
```

## 🎯 Project Scope and Limitations

| Included in Project | Outside Project Scope |
|---|---|
| Diabetes-risk estimation | Medical diagnosis |
| Dataset preprocessing | Prescribing medication |
| ML model training and tuning | Guaranteed prediction accuracy |
| Model evaluation and comparison | Clinical validation |
| Web-based prediction interface | Replacing healthcare professionals |
| Rule-based recommendations | Medical treatment decisions |

## ✅ Project Completion Checklist

### Completed Work

- [x] Project proposal and planning
- [x] Dataset collection and exploration
- [x] Exploratory Data Analysis (EDA)
- [x] Data cleaning and preprocessing
- [x] Feature preparation
- [x] Train-test splitting
- [x] SVM model training and tuning
- [x] Random Forest model training and tuning
- [x] KNN model training and tuning
- [x] Model evaluation and comparison
- [x] Accuracy, precision, recall, and F1-score calculation
- [x] Best model selection
- [x] Flask application development
- [x] Frontend development using HTML and CSS
- [x] Prediction functionality
- [x] Rule-based recommendation system
- [x] Prediction result display
- [x] Safety messages and medical disclaimer
- [x] Project documentation

### Future Improvements

- [ ] Integration of additional datasets
- [ ] Support for additional health conditions
- [ ] Urdu-language interface
- [ ] More advanced recommendation logic
- [ ] Further model optimization and validation

## 📚 References

1. [CDC – Diabetes Resources](https://www.cdc.gov/diabetes/)
2. [WHO – Diabetes Fact Sheet](https://www.who.int/news-room/fact-sheets/detail/diabetes)
3. [Scikit-learn Documentation](https://scikit-learn.org/stable/user_guide.html)
4. [UCI Machine Learning Repository](https://archive.ics.uci.edu/)

## 👥 Project Team

| Name | Registration |
|---|---|
| Mudassar Ahmad | BSDS-005 |
| Muhammad Abdullah | BSDS-016 |
| Nouman Ghazi | BSAI-026 |

**University:** Superior University, Lahore – Gold Campus  
**Program:** Bachelor of Science in Data Science  
**Semester:** 4th Semester  
**Course:** Machine Learning

## 📄 License

This project is released under the [MIT License](LICENSE).

---

<div align="center">

**⭐ If you find this project interesting, consider giving it a star!**

*Built with Python, Machine Learning, and Flask.*

**Educational project — not a medical diagnostic tool.**

</div>
