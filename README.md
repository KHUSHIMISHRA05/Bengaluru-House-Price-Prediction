
# 🏡 Bengaluru House Price Prediction

A Machine Learning web application that predicts house prices in Bengaluru based on location, total area, number of bedrooms, and bathrooms.

## 🚀 Project Overview

This project uses Linear Regression to estimate residential property prices in Bengaluru. It provides an interactive dashboard built using Streamlit.

## ✨ Features

- Predict house prices in Bengaluru.
- Select property location.
- Enter total area in square feet.
- Select number of BHK and bathrooms.
- Display estimated property price in lakhs.
- Categorize properties into Budget, Premium, and Luxury.
- View model performance metrics.
- Interactive and user-friendly dashboard.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Linear Regression
- Streamlit
- JSON

## 📊 Dataset

Bengaluru House Data

Source: [Kaggle Dataset](https://www.kaggle.com/datasets/amitabhajoy/bengaluru-house-price-data)

## 🤖 Machine Learning Model

**Algorithm:** Linear Regression

**Performance:**
- R² Score: 86.29%
- Mean Absolute Error (MAE): ₹16.16 Lakhs
- Root Mean Squared Error (RMSE): ₹26.67 Lakhs

## ▶️ How to Run the Project

1. Clone or download this repository.
2. Open the project folder in VS Code.
3. Install dependencies:

   ```bash
   pip install streamlit
   ```

4. Run the application:

   ```bash
   python -m streamlit run app.py
   ```

5. Open the local URL displayed in the terminal.

## 📁 Project Structure

```text
Bengaluru_House_Price_Prediction_New/
│
├── app.py
├── app_backup.py
├── README.md
├── .gitignore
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
B.Tech Data Science Student

## 📌 Future Improvements

- Add more machine learning algorithms.
- Improve prediction accuracy.
- Add interactive data visualizations.
- Deploy the application online.
