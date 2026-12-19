# 🏠 House Price Prediction | Machine Learning

<p align="center">
  <b>Predict house prices using Machine Learning and explore predictions through an interactive Streamlit web application.</b>
</p>

---

## 📌 Project Overview

The **House Price Prediction** project is a Machine Learning application designed to predict the selling price of a house based on its property characteristics.

The application takes numerical and categorical inputs such as lot area, year built, overall condition, building type, exterior material, and basement area to generate a predicted house price.

The project combines a trained Machine Learning model with an interactive **Streamlit interface**, making predictions simple and accessible.

## ✨ Features

- 🏡 Predict house prices using property information.
- 📊 Handle numerical and categorical features.
- 🔄 One-Hot Encoding for categorical variables.
- 🎛️ Interactive input fields, sliders, and dropdown menus.
- ⚡ Real-time predictions through Streamlit.
- 💰 Display predicted house price in a readable format.

## 🧠 Machine Learning

The project uses a trained Machine Learning regression model loaded using Joblib.

**Input Features:**

| Feature | Description |
|---|---|
| MSSubClass | Building class |
| LotArea | Lot size |
| OverallCond | Overall house condition |
| YearBuilt | Original construction year |
| YearRemodAdd | Remodeling year |
| BsmtFinSF2 | Type 2 finished basement area |
| TotalBsmtSF | Total basement area |
| MSZoning | Zoning classification |
| LotConfig | Lot configuration |
| BldgType | Building type |
| Exterior1st | Exterior covering material |

Categorical features are transformed using One-Hot Encoding before being passed to the prediction model.

## 🛠️ Technologies Used

- **Python** – Programming language
- **Pandas** – Data manipulation
- **NumPy** – Numerical operations
- **Scikit-learn** – Machine Learning
- **Joblib** – Model loading and serialization
- **Streamlit** – Interactive web application
- **Jupyter Notebook** – Model development

## 📂 Project Structure

```text
House-Price-Prediction/
│
├── house_price_prediction_model.ipynb
├── HousePricePrediction.csv
├── house_price_prediction.pkl
├── app.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 2. Navigate to the project directory

```bash
cd House-Price-Prediction
```

### 3. Install dependencies

```bash
pip install pandas numpy scikit-learn streamlit joblib jupyter
```

### 4. Run the Streamlit application

Make sure `house_price_prediction.pkl` is present in the project directory.

```bash
streamlit run app.py
```

The application will open in your browser.

## 🚀 How to Use

1. Launch the Streamlit application.
2. Enter the numerical property details.
3. Select the categorical property information.
4. Click the **Predict Price** button.
5. View the predicted house price.

## 📚 Dataset

The project uses `HousePricePrediction.csv`, containing house-related features and the target variable `SalePrice`.

The dataset contains 2,919 records and 13 columns, including the target variable.

## 🎯 Learning Outcomes

Through this project, I explored:

- Preparing data for Machine Learning.
- Understanding numerical and categorical features.
- Encoding categorical variables.
- Building a regression-based prediction workflow.
- Saving and loading trained ML models using Joblib.
- Deploying Machine Learning models using Streamlit.

## 🔮 Future Improvements

- Experiment with multiple regression algorithms.
- Improve prediction accuracy through hyperparameter tuning.
- Add model evaluation metrics such as MAE, MSE, RMSE, and R².
- Improve the user interface and prediction visualization.
- Deploy the application online.

---

## 👨‍💻 Author

**Meet Shimpi**

AI Student | Machine Learning Enthusiast | Aspiring AI Engineer

- GitHub: [@meetshimpi52-ai](https://github.com/meetshimpi52-ai)

---

⭐ If you find this project interesting, consider giving this repository a star!

**Built with Python, Machine Learning & curiosity.** 🚀
