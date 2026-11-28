import streamlit as st
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

st.set_page_config(
    page_title="Business Insights",
    page_icon="💡",
    layout="wide"
)

st.title("💡 Business Insights")

st.write(
    "Business recommendations generated from "
    "the customer segmentation model."
)

# Load dataset
df = pd.read_csv("data/customers.csv")

features = [
    "Age",
    "AnnualIncome",
    "SpendingScore",
    "PurchaseFrequency"
]

X = df[features]

# Scale data
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# K-Means
kmeans = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)

df["Cluster"] = kmeans.fit_predict(X_scaled)

# Cluster summary
cluster_summary = df.groupby("Cluster")[
    ["Age", "AnnualIncome", "SpendingScore", "PurchaseFrequency"]
].mean()

# Identify segments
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

# ------------------------------
# SEGMENT COUNTS
# ------------------------------

segment_counts = df["CustomerSegment"].value_counts()

st.subheader("📊 Customer Segment Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "⭐ High Value",
        segment_counts.get("High Value Customers", 0)
    )

with col2:
    st.metric(
        "👥 Moderate",
        segment_counts.get("Moderate Customers", 0)
    )

with col3:
    st.metric(
        "🔄 Low Engagement",
        segment_counts.get("Low Engagement Customers", 0)
    )


# ------------------------------
# RECOMMENDATIONS
# ------------------------------

st.subheader("🎯 Recommended Strategies")

st.success(
    "⭐ High Value Customers\n\n"
    "Focus on loyalty programs, premium products, "
    "exclusive offers and early access to new products."
)

st.info(
    "👥 Moderate Customers\n\n"
    "Use personalized promotions, product recommendations "
    "and targeted discounts to increase purchase frequency."
)

st.warning(
    "🔄 Low Engagement Customers\n\n"
    "Use re-engagement campaigns, limited-time discounts "
    "and personalized communication to bring customers back."
)


# ------------------------------
# CLUSTER SUMMARY
# ------------------------------

st.subheader("📈 Cluster Characteristics")

st.dataframe(
    cluster_summary,
    use_container_width=True
)


# ------------------------------
# DISTRIBUTION
# ------------------------------

st.subheader("📊 Customer Distribution")

st.bar_chart(segment_counts)