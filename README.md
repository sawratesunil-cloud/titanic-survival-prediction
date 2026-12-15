🚢 Titanic Survival Prediction

A Machine Learning mini project that predicts whether a passenger survived the Titanic disaster based on passenger information.

The project uses a Decision Tree Classifier with a Scikit-learn Pipeline for data preprocessing and prediction. An interactive web application is built using Streamlit and deployed online.

🌐 Live Demo

"Try the Titanic Survival Prediction App" (https://titanic-survival-prediction7875.streamlit.app/)

📌 Project Overview

The objective of this project is to build a machine learning model that predicts passenger survival based on features such as passenger class, gender, age, family members, fare, and embarkation port.

This project helped me understand the complete machine learning workflow, from data preprocessing and model training to saving the model and deploying a web application.

🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Pickle
- Jupyter Notebook
- GitHub

⚙️ Machine Learning Workflow

1. Data Loading and Exploration
2. Data Preprocessing
3. Handling Missing Values using "SimpleImputer"
4. Categorical Feature Encoding using "OneHotEncoder"
5. Feature Scaling using "StandardScaler"
6. Combining preprocessing steps using "ColumnTransformer"
7. Building a Machine Learning Pipeline
8. Model Training using "DecisionTreeClassifier"
9. Model Evaluation
10. Saving the trained model using Pickle
11. Building and deploying the Streamlit application

📊 Model Performance

- Algorithm: Decision Tree Classifier
- Test Accuracy: 76%

Accuracy is based on the test dataset used in this project.

📂 Project Structure

Titanic-Survival-Prediction/
│
├── app.py
├── pipe.pkl
├── train_model.ipynb
├── requirements.txt
└── README.md

🚀 Run the Project Locally

1. Clone the repository

git clone https://github.com/sawratesunil-cloud/titanic-survival-prediction.git

2. Navigate to the project folder

cd titanic-survival-prediction

3. Install dependencies

pip install -r requirements.txt

4. Run the Streamlit application

streamlit run app.py

📥 Input Features

The application takes the following passenger details:

- Passenger Class (Pclass)
- Gender (Sex)
- Age
- Siblings/Spouses aboard (SibSp)
- Parents/Children aboard (Parch)
- Ticket Fare
- Embarkation Port (Embarked)

🎯 Key Learnings

- Understanding the machine learning workflow
- Data cleaning and preprocessing
- Handling missing values
- Encoding categorical variables
- Feature scaling
- Building Scikit-learn Pipelines
- Training and evaluating classification models
- Saving and loading trained ML models
- Deploying machine learning applications using Streamlit

👨‍💻 Author

Sunil Sawrate

BCA Student | Aspiring AI/ML Engineer

- GitHub: "sawratesunil-cloud" (https://github.com/sawratesunil-cloud)
- LinkedIn: "My LinkedIn Profile" (https://www.linkedin.com/in/sunil-sawrate-b9b327312/)

---

⭐ If you find this project interesting, feel free to explore the repository!
