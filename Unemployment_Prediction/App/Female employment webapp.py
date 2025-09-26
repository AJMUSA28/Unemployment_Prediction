import streamlit as st
import pickle
import numpy as np

# Loading the Linear Regression model from the pickle file
def load_model():
    with open('C:\\Users\\hp\\Documents\\data science file\\Unemloyment rate PROJECT\\tuned_linear_regression_model.pkl', 'rb') as file:
        model = pickle.load(file)
    return model

# Function to make predictions
def predict(model, features):
    # Ensure the features are in the right format for prediction
    features = np.array(features).reshape(1, -1)
    prediction = model.predict(features)
    return prediction[0]

# Streamlit web app
def main():
    # Adding custom CSS for the pink stripe and black background
    st.markdown(
        """
        <style>
        .title-stripe {
            background-color: #ff69b4;  /* Pink color */
            padding: 10px;
            border-radius: 10px;
            text-align: center;
            color: white;
        }
        .reportview-container {
            background: black;
            color: white;
        }
        </style>
        """, 
        unsafe_allow_html=True
    )

    # Title with the pink stripe
    st.markdown('<div class="title-stripe"><h1>Female Unemployment Prediction</h1></div>', unsafe_allow_html=True)

    # Load the model
    model = load_model()
    
    st.write("Enter the input values (features) for prediction:")
    
    # Input fields for the features (assuming the model expects multiple features)
    feature1 = st.number_input("Input Year from 1995", value=0.0)
    
    # Collect the input values into a list
    features = [feature1]
    
    # When the user clicks "Predict"
    if st.button("Predict"):
        # Make the prediction
        prediction = predict(model, features)
        
        # Display the predicted result
        st.success(f"The predicted value of female rate of unemployment this year is: {prediction}")

if __name__ == "__main__":
    main()
