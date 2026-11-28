import streamlit as st
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

st.set_page_config(
    page_title="Customer Prediction",
    page_icon="🔮",
    layout="wide"
)

st.title("🔮 Customer Segment Prediction")

st.write(
    "Enter customer information below and the ML model "
    "will predict the customer's segment."
)

# Load dataset
df = pd.read_csv("data/customers.csv")

# Features used by the ML model
features = [
    "Age",
    "AnnualIncome",
    "SpendingScore",
    "PurchaseFrequency"
]

X = df[features]

# Scale existing customer data
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Train K-Means
kmeans = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)

df["Cluster"] = kmeans.fit_predict(X_scaled)

# Calculate cluster characteristics
cluster_summary = df.groupby("Cluster")[
    ["Age", "AnnualIncome", "SpendingScore", "PurchaseFrequency"]
].mean()

# Find high-value and low-engagement clusters
high_value_cluster = cluster_summary[
    ["SpendingScore", "PurchaseFrequency"]
].mean(axis=1).idxmax()

low_engagement_cluster = cluster_summary[
    ["SpendingScore", "PurchaseFrequency"]
].mean(axis=1).idxmin()


def get_segment(cluster):

    if cluster == high_value_cluster:
        return "High Value Customers"

    elif cluster == low_engagement_cluster:
        return "Low Engagement Customers"

    else:
        return "Moderate Customers"


# ------------------------------
# CUSTOMER INPUT
# ------------------------------

st.subheader("👤 Enter Customer Details")

col1, col2 = st.columns(2)

with col1:

    age = st.number_input(
        "Age",
        min_value=18,
        max_value=100,
        value=25
    )

    annual_income = st.number_input(
        "Annual Income",
        min_value=0,
        max_value=500000,
        value=50000,
        step=5000
    )

with col2:

    spending_score = st.number_input(
        "Spending Score",
        min_value=0,
        max_value=100,
        value=50
    )

    purchase_frequency = st.number_input(
        "Purchase Frequency",
        min_value=0,
        max_value=100,
        value=10
    )


# ------------------------------
# PREDICTION
# ------------------------------

if st.button("🔮 Predict Customer Segment", type="primary"):

    customer_data = pd.DataFrame({
        "Age": [age],
        "AnnualIncome": [annual_income],
        "SpendingScore": [spending_score],
        "PurchaseFrequency": [purchase_frequency]
    })

    customer_scaled = scaler.transform(customer_data)

    predicted_cluster = kmeans.predict(customer_scaled)[0]

    predicted_segment = get_segment(predicted_cluster)

    st.divider()

    st.subheader("🎯 Prediction Result")

    st.success(
        f"Predicted Segment: **{predicted_segment}**"
    )

    if predicted_segment == "High Value Customers":

        st.info(
            "💡 Recommendation: Offer loyalty rewards, "
            "exclusive products and personalized offers."
        )

    elif predicted_segment == "Moderate Customers":

        st.info(
            "💡 Recommendation: Use personalized promotions "
            "to increase spending and purchase frequency."
        )

    else:

        st.warning(
            "💡 Recommendation: Use re-engagement campaigns, "
            "discounts and targeted offers."
        )