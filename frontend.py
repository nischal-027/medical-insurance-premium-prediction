
import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/predict"

st.title("Medical Insurance Charges Predictor")
st.markdown("Enter your details below:")

# Input fields (match the Pydantic model in FastAPI)
age = st.number_input("Age", min_value=1, max_value=119, value=30, step=1)

sex = st.selectbox("Sex", options=["female", "male"])

bmi = st.number_input(
    "BMI", min_value=10.0, max_value=60.0, value=25.0, step=0.1
)

children = st.number_input(
    "Number of children", min_value=0, max_value=3, value=0, step=1
)

smoker = st.selectbox("Are you a smoker?", options=["no", "yes"])

region = st.selectbox(
    "Region",
    options=["northeast", "northwest", "southeast", "southwest"]
)

if st.button("Predict Insurance Charges"):

    input_data = {
        "age": int(age),
        "sex": sex,
        "bmi": float(bmi),
        "children": int(children),
        "smoker": smoker,
        "region": region,
    }

    try:
        response = requests.post(
            API_URL,
            json=input_data,
            timeout=10
        )

        result = response.json()

        if response.status_code == 200 and "predicted_category" in result:
            charges = result["predicted_category"]

            st.success(
                f"Predicted Insurance Charges: **${charges:,.2f}**"
            )

        else:
            st.error(f"API Error: {response.status_code}")
            st.write(result)

    except requests.exceptions.ConnectionError:
        st.error(
            "❌ Could not connect to the FastAPI server. "
            "Make sure it's running."
        )

    except requests.exceptions.Timeout:
        st.error("⏱️ The request timed out. Please try again.")

    except requests.exceptions.RequestException as e:
        st.error(f"Request Error: {e}")
