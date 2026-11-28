import streamlit as st
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

st.title("Customer Segmentation")

df = pd.read_csv("data/customers.csv")

features = [
    "Age",
    "AnnualIncome",
    "SpendingScore",
    "PurchaseFrequency"
]

X = df[features]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

kmeans = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)

df["Cluster"] = kmeans.fit_predict(X_scaled)

cluster_summary = df.groupby("Cluster")[
    ["Age", "AnnualIncome", "SpendingScore", "PurchaseFrequency"]
].mean()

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


df["CustomerSegment"] = df["Cluster"].apply(get_segment)

st.subheader("👥 Customer Groups")

st.dataframe(
    df,
    use_container_width=True
)

st.subheader("📊 Segment Distribution")

# ==============================
# SEGMENT SUMMARY
# ==============================

st.subheader("Segment Summary")

summary = df.groupby("CustomerSegment").agg(
    Customers=("CustomerID", "count"),
    AvgIncome=("AnnualIncome", "mean"),
    AvgSpending=("SpendingScore", "mean"),
    AvgPurchases=("PurchaseFrequency", "mean")
).round(2)

st.dataframe(
    summary,
    use_container_width=True
)

st.bar_chart(
    df["CustomerSegment"].value_counts()
)

st.subheader("💰 Income vs Spending")

st.scatter_chart(
    df,
    x="AnnualIncome",
    y="SpendingScore",
    color="CustomerSegment",
    size="PurchaseFrequency"
)

# ==============================
# DOWNLOAD RESULTS
# ==============================

st.divider()

st.subheader("📥 Download Segmentation Results")

# Convert dataframe to CSV
csv_data = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="📥 Download Customer Segmentation CSV",
    data=csv_data,
    file_name="customer_segmentation_results.csv",
    mime="text/csv",
    type="primary"
)