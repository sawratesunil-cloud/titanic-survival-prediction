
import streamlit as st
import pandas as pd
import pickle

# Page configuration
st.set_page_config(
    page_title="Titanic Survival Prediction",
    page_icon="🚢",
    layout="centered"
)

# Load trained ML pipeline
@st.cache_resource
def load_model():
    with open("pipe.pkl", "rb") as file:
        return pickle.load(file)

model = load_model()

# Website heading
st.title("🚢 Titanic Survival Prediction")

st.write(
    "Enter passenger details to predict "
    "whether the passenger would survive."
)

st.divider()

# Passenger information
pclass = st.selectbox(
    "Passenger Class",
    [1, 2, 3]
)

sex = st.selectbox(
    "Gender",
    ["male", "female"]
)

age = st.number_input(
    "Age",
    min_value=0.0,
    max_value=100.0,
    value=25.0
)

sibsp = st.number_input(
    "Siblings/Spouses Aboard",
    min_value=0,
    value=0
)

parch = st.number_input(
    "Parents/Children Aboard",
    min_value=0,
    value=0
)

fare = st.number_input(
    "Ticket Fare",
    min_value=0.0,
    value=32.0
)

embarked = st.selectbox(
    "Embarkation Port",
    ["S", "C", "Q"]
)

# Prediction
if st.button("Predict Survival"):

    input_data = pd.DataFrame({
        "Pclass": [pclass],
        "Sex": [sex],
        "Age": [age],
        "SibSp": [sibsp],
        "Parch": [parch],
        "Fare": [fare],
        "Embarked": [embarked]
    })

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.success("🎉 Passenger is predicted to survive!")
    else:
        st.error("Passenger is predicted not to survive.")
