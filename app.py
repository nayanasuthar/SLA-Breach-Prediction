import streamlit as st
import joblib
import pandas as pd

# 1. Load the trained ML pipeline
model = joblib.load("sla_breach_model.pkl")

# 2. Application title
st.title("Support Ticket SLA Breach Predictior")

st.write(
    "Predict whether a support ticket is at risk of breaching "
    "the illustrative 24-hour SLA."
)

st.divider()

# 3. Input section
st.header("Enter Ticket Details")

priority = st.selectbox(
    "Ticket Priority",
    ["urgent", "high", "normal", "low"]
)

channel = st.selectbox(
    "Support Channel",
    ["email", "chat", "phone", "in-app"]
)

queue = st.selectbox(
    "Support Queue",
    ["technical", "integrations", "billing",
     "account", "onboarding"]
)

opened_hour = st.slider(
    "Ticket Opening Hour",
    min_value=0,
    max_value=23,
    value=10
)

opened_day = st.selectbox(
    "Day of the Week",
    options=list(range(7)),
    format_func=lambda x: [
        "Monday", "Tuesday", "Wednesday",
        "Thursday", "Friday", "Saturday", "Sunday"
    ][x]
)

# 4. Calculate weekend feature
is_weekend = 1 if opened_day >= 5 else 0

# 5. Prediction button
if st.button("Predict SLA Breach Risk"):

    # Prepare input in the same format as model training
    input_data = pd.DataFrame({
        "priority": [priority],
        "channel": [channel],
        "queue": [queue],
        "opened_hour": [opened_hour],
        "opened_day": [opened_day],
        "is_weekend": [is_weekend]
    })

    # 6. Predict breach probability
    probability = model.predict_proba(input_data)[0][1]

    # 7. Apply our selected threshold
    threshold = 0.35

    st.divider()
    st.header("Prediction Result")

    st.metric(
        "Estimated SLA Breach Probability",
        f"{probability * 100:.2f}%"
    )

    if probability >= threshold:
        st.error(
            "HIGH RISK: This ticket should be reviewed by a manager."
        )
    else:
        st.success(
            "LOWER PREDICTED RISK: Continue normal monitoring."
        )

    st.progress(float(probability))

    st.caption(
        "This is a model-based estimate, not a guarantee. "
        "Human review is required."
    )
