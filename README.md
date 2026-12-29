# 🏡 Bengaluru House Price Prediction

A Machine Learning web application that predicts residential property prices in Bengaluru based on location, total area, number of bedrooms (BHK), and bathrooms.

The project includes data cleaning, Exploratory Data Analysis (EDA), model comparison, prediction, and an interactive dashboard built using Streamlit.

## 🚀 Live Demo

**Live Application:**  
https://bengaluru-house-price-prediction-vd74trj42rcvmmfusdrvwb.streamlit.app/

**GitHub Repository:**  
https://github.com/KHUSHIMISHRA05/Bengaluru-House-Price-Prediction

## 📌 Project Overview

The objective of this project is to estimate residential property prices in Bengaluru using Machine Learning techniques.

Users can enter property details through an interactive dashboard and receive an estimated property price in lakhs.

The project also explores different regression algorithms to compare their predictive performance.

## ✨ Features

- Predict house prices in Bengaluru.
- Select property location.
- Enter total area in square feet.
- Select number of BHK and bathrooms.
- Display estimated property price in lakhs.
- Categorize properties into Budget, Premium, and Luxury.
- Perform Exploratory Data Analysis (EDA).
- Compare multiple Machine Learning models.
- Analyze prediction errors and feature importance.
- Automated model testing.
- Interactive Streamlit dashboard.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Linear Regression
- Decision Tree Regression
- Random Forest Regression
- Streamlit
- JSON

## 📊 Dataset

**Dataset:** Bengaluru House Data

**Source:** [Kaggle – Bengaluru House Price Data](https://www.kaggle.com/datasets/amitabhajoy/bengaluru-house-price-data)

- Original dataset: 13,320 records.
- Cleaned dataset: 13,258 records.
- 62 records removed during data cleaning.

The dataset contains property information such as location, total square footage, BHK, bathrooms, and price.

## 🔍 Exploratory Data Analysis (EDA)

Exploratory Data Analysis was performed to understand the dataset and identify important patterns.

The analysis includes:

- Missing value analysis.
- Area type distribution.
- Property price distribution.
- BHK distribution.
- Relationship between BHK and property prices.

EDA visualizations are saved in the `eda_outputs/` directory.

## 🤖 Machine Learning Models

Three regression algorithms were trained and evaluated:

1. Linear Regression
2. Decision Tree Regressor
3. Random Forest Regressor

### Model Comparison

The following results were obtained during the experimental model comparison:

| Model | R² Score | MAE (Lakhs) | RMSE (Lakhs) |
|---|---:|---:|---:|
| Linear Regression | 50.73% | 42.24 | 102.64 |
| Decision Tree | 64.64% | 35.70 | 86.96 |
| Random Forest | 68.21% | 32.78 | 82.45 |

**Best Experimental Model:** Random Forest Regressor

Random Forest achieved the highest R² score and the lowest MAE and RMSE among the three models in this experiment.

### Deployed Application Model

The current Streamlit application uses the previously trained Linear Regression model, with its parameters stored in JSON format.

Its previously reported evaluation metrics are:

- R² Score: 86.29%
- Mean Absolute Error (MAE): ₹16.16 Lakhs
- Root Mean Squared Error (RMSE): ₹26.67 Lakhs

**Note:** The deployed model metrics and experimental comparison metrics come from different training and evaluation setups. They should not be directly compared.

## 📉 Model Evaluation and Analysis

Additional experiments were performed to understand model performance:

- Actual vs. predicted price analysis.
- High-error property investigation.
- Training vs. testing performance comparison.
- Hyperparameter tuning experiments.
- Log transformation experiment.
- Random Forest feature importance analysis.

These experiments helped identify prediction errors, generalization gaps, and areas for further improvement.

## 🧪 Automated Testing

A separate test script, `test_model.py`, was created to validate the prediction logic.

The test suite checks:

- Model parameter file availability.
- Required JSON keys.
- Feature and coefficient consistency.
- Availability of location information.
- Numeric and finite prediction output.
- Non-negative prediction values.

**Run tests using:**

```bash
python -m unittest test_model.py
```

**Test Result:** All 6 automated tests passed.

## ▶️ How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/KHUSHIMISHRA05/Bengaluru-House-Price-Prediction.git
```

### 2. Open the project folder

```bash
cd Bengaluru-House-Price-Prediction
```

### 3. Install dependencies

```bash
pip install streamlit pandas numpy matplotlib seaborn scikit-learn
```

### 4. Run the application

```bash
python -m streamlit run app.py
```

### 5. Open the application

Open the local URL displayed in your terminal.

## 📁 Project Structure

```text
Bengaluru_House_Price_Prediction_New/
│
├── app.py
├── app_backup.py
├── eda_analysis.py
├── test_model.py
├── README.md
├── .gitignore
│
├── eda_outputs/
│   ├── missing_values.png
│   ├── area_type_distribution.png
│   ├── price_distribution.png
│   ├── bhk_distribution.png
│   └── price_vs_bhk.png
│
├── model/
│   ├── Bengaluru_House_Data.csv
│   ├── model_parameters.json
│   ├── columns.json
│   └── bangalore_home_prices_model.pickle
│
└── screenshots/
    ├── home_page.png
    └── prediction_result.png
```

## 🖥️ Application Screenshots

### Home Page

![Home Page](screenshots/home_page.png)

### Prediction Result

![Prediction Result](screenshots/prediction_result.png)

## 👩‍💻 Author

**Khushi Mishra**  
B.Tech – Data Science

## 🔮 Future Improvements

- Integrate the best-performing experimental model into the deployed application after proper validation.
- Improve prediction accuracy through further feature engineering.
- Explore additional Machine Learning algorithms.
- Add more interactive data visualizations.
- Improve model generalization on unseen property data.