# 🏦 Bank Loan Repayment Prediction

## 📌 Project Overview

This project aims to develop a **Machine Learning solution to predict whether a bank loan applicant is likely to repay their loan or default** based on their personal and financial characteristics.

The main objective is to help financial institutions assess credit risk, identify potentially high-risk applicants, and improve their lending decision-making process.

The model performs a binary classification task:

- **Loan Repayment:** The applicant is predicted to repay the loan.
- **Loan Default:** The applicant is predicted to default on the loan.

## 🎯 Project Objectives

- Explore and understand banking loan datasets.
- Perform data cleaning and preprocessing.
- Conduct Exploratory Data Analysis (EDA).
- Identify key factors influencing loan repayment.
- Train and compare different Machine Learning classification models.
- Evaluate model performance using relevant classification metrics.
- Build a web application using Flask to make predictions.

## 🛠️ Technologies and Tools

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical computing |
| Scikit-learn | Machine Learning and model evaluation |
| Matplotlib | Data visualization |
| Seaborn | Exploratory Data Analysis |
| Flask | Web application development |
| HTML / CSS | User interface |

## 🔍 Methodology

The project follows a structured Machine Learning workflow:

**1. Data Understanding**
- Loading and inspecting the dataset.
- Understanding feature distributions.
- Identifying missing values and inconsistencies.

**2. Data Preprocessing**
- Handling missing values.
- Preparing features for model training.
- Encoding categorical variables where necessary.
- Preparing training and testing datasets.

**3. Exploratory Data Analysis (EDA)**
- Analyzing relationships between variables.
- Studying patterns associated with loan repayment.
- Visualizing relevant distributions and correlations.

**4. Model Development**
- Implementing Logistic Regression.
- Training the model on the prepared dataset.
- Generating predictions on unseen test data.

**5. Model Evaluation**
- Evaluating classification performance.
- Analyzing the confusion matrix.
- Measuring Accuracy, Precision, and F1-score.

## 🤖 Machine Learning Model

### Logistic Regression

Logistic Regression was implemented as the classification algorithm for this project.

It estimates the probability of an observation belonging to a particular class and is suitable for binary classification problems.

The model was evaluated using a test dataset.
## 📊 Model Evaluation

The models are evaluated using the following performance metrics:

- **Accuracy:** Measures the proportion of correctly classified observations.
- **Precision:** Measures how many predicted positive cases are actually positive.
- **Recall:** Measures the model's ability to identify actual positive cases.
- **AUC-ROC:** Measures the model's ability to distinguish between the two classes.

These metrics provide a comprehensive assessment of model performance, particularly in the context of credit risk prediction.

## 🌐 Web Application

A web application developed with Flask allows users to enter an applicant's information and obtain a prediction from the trained Machine Learning model.

### Main Features

- Input form for applicant information.
- Data preprocessing before prediction.
- Machine Learning-based loan repayment prediction.
- Display of prediction results through a web interface.

## 📁 Project Structure

```text
Bank-Loan-Prediction/
│
├── statique/              # Static files (CSS, images, etc.)
│
├── templates/             # HTML templates for the Flask application
│
├── app.py                 # Main Flask application
│
├── demo.ipynb             # Project demonstration notebook
│
├── loanBank.ipynb         # Data analysis and model development
│
├── logistic_model.pkl     # Serialized Logistic Regression model
│
├── train.csv              # Training dataset
│
├── test.csv               # Testing dataset
│
└── README.md              # Project documentation
```


## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Cephas24/Bank-Loan-Prediction.git
```

### 2. Navigate to the project directory

```bash
cd Bank-Loan-Prediction
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

Open your browser and navigate to:

```text
http://127.0.0.1:5000
```

## 🚀 Future Improvements

- Hyperparameter tuning to improve model performance.
- Handling class imbalance.
- Model interpretability using SHAP.
- Comparison with additional classification algorithms.
- Cloud deployment.
- Model performance monitoring.

## 👨‍💻 Author

**Kayaba Jean Cephas SANDWIDI**

Data Science Engineering Student
- LinkedIn: [heiscephas](https://www.linkedin.com/in/heiscephas/)

---





*This project was developed as part of my practical learning journey in Data Science, Machine Learning, and web application development.*
