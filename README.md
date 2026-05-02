# 🎓 Student Performance Prediction System

## 📌 Overview

The Student Performance Prediction System is an end-to-end Machine Learning project designed to analyze and predict student academic performance based on behavioral and academic factors.

This project simulates a real-world education analytics system using synthetic data, making it suitable for scenarios where real student data is unavailable.

---

## 🚀 Key Features

- Synthetic dataset generation (realistic simulation)
- Data preprocessing and cleaning pipeline
- Exploratory Data Analysis (EDA)
- Multiple ML models:
  - Linear Regression
  - Random Forest Regressor
- Model evaluation using:
  - R² Score
  - Mean Absolute Error (MAE)
- Feature importance analysis (model explainability)
- Interactive Streamlit dashboard for predictions
- Model saving and prediction export

---

## 🧠 Problem Statement

Educational institutions often struggle to identify underperforming students early.

This system helps:
- Predict student performance
- Identify key influencing factors
- Enable data-driven academic interventions

---

## 🏗️ Project Architecture

Student Data → Preprocessing → Feature Engineering → ML Models → Prediction → Insights

---

## 📂 Project Structure

Student-Performance-Prediction/

├── data/  
│   └── students.csv  

├── images/  
│   ├── dashboard_ui.png  
│   ├── dataset_preview.png  
│   ├── feature_importance.png  
│   ├── metrics.png  
│   ├── model_results.png  
│   ├── prediction_result.png  
│   ├── predictions_output.png  
│   └── project_structure.png  

├── models/  
│   ├── linear_model.pkl  
│   └── rf_model.pkl  

├── notebooks/  

├── outputs/  
│   ├── metrics.txt  
│   └── predictions.csv  

├── src/  
│   ├── data_generator.py  
│   ├── evaluate.py  
│   ├── model.py  
│   ├── predict.py  
│   └── preprocessing.py  

├── app.py  
├── main.py  
├── requirements.txt  
└── README.md  

---

## ⚙️ Installation & Setup

1. Clone the repository
git clone <your-repo-url>  
cd Student-Performance-Prediction  

2. Install dependencies
pip install -r requirements.txt  

---

## ▶️ How to Run

Run model training:
python main.py  

This will:
- Generate dataset
- Train models
- Evaluate performance
- Save models
- Save predictions

Run dashboard:
streamlit run app.py  

---

## 📊 Model Performance

The project compares:
- Linear Regression
- Random Forest Regressor

Evaluation metrics:
- R² Score
- Mean Absolute Error (MAE)

Random Forest performs better due to non-linear learning capability.

---

## 📸 Project Screenshots

Dataset Preview  
![Dataset](images/dataset_preview.png)

Model Results  
![Model Results](images/model_results.png)

Predictions Output  
![Predictions](images/predictions_output.png)

Feature Importance  
![Feature Importance](images/feature_importance.png)

Metrics  
![Metrics](images/metrics.png)

Dashboard UI  
![Dashboard](images/dashboard_ui.png)

Prediction Result  
![Prediction](images/prediction_result.png)

---

## 🧪 Virtual Simulation

Since real student data is not available, the dataset is synthetically generated using:
- Random distributions
- Realistic academic patterns
- Noise injection

This simulates real-world student behavior.

---

## 💡 Key Insights

- Study hours and previous marks strongly influence performance
- Attendance has moderate impact
- Sleep also contributes to results
- Random Forest captures complex relationships better

---

## 🔍 Future Improvements

- Use real-world datasets
- Add classification (pass/fail)
- Deploy using FastAPI
- Add authentication system
- Integrate database

---

## 🎯 Learning Outcomes

- End-to-end ML pipeline development
- Model comparison & evaluation
- Feature importance & explainability
- Dashboard development using Streamlit
- GitHub-ready project structuring

---

## 🙏 Acknowledgement

Special thanks to my mentor Umesh Yadav Sir for continuous guidance, support, and motivation throughout this project.  
His mentorship helped shape this project into an industry-oriented solution.

---

## 📌 Author

Tirtha Sen

---

## ⭐ If you found this project useful, consider giving it a star!