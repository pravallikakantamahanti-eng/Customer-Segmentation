import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Customer Segmentation Dashboard",
    page_icon="👥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==============================
# HEADER
# ==============================

st.title("👥 Customer Segmentation System")

st.markdown(
    "### 📊 AI-Powered Customer Behavior Analysis"
)

st.write(
    "An intelligent system that uses Machine Learning "
    "to identify customer groups based on their "
    "purchasing behavior and characteristics."
)

st.divider()

# ==============================
# LOAD DATA
# ==============================

df = pd.read_csv("data/customers.csv")

# ==============================
# KPI CARDS
# ==============================

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "👥 Total Customers",
        len(df)
    )

with col2:
    st.metric(
        "💰 Average Income",
        f"₹{df['AnnualIncome'].mean():,.0f}"
    )

with col3:
    st.metric(
        "🛍️ Average Spending",
        f"{df['SpendingScore'].mean():.1f}"
    )

with col4:
    st.metric(
        "🛒 Avg Purchase Frequency",
        f"{df['PurchaseFrequency'].mean():.1f}"
    )

st.divider()

# ==============================
# DATASET
# ==============================

st.subheader("📋 Customer Dataset")

st.dataframe(
    df,
    use_container_width=True
)

st.divider()

# ==============================
# QUICK ANALYSIS
# ==============================

st.subheader("📈 Quick Customer Analysis")

col1, col2 = st.columns(2)

with col1:

    st.markdown("#### 💰 Annual Income")

    st.bar_chart(
        df.set_index("CustomerID")["AnnualIncome"]
    )

with col2:

    st.markdown("#### 🛍️ Spending Score")

    st.bar_chart(
        df.set_index("CustomerID")["SpendingScore"]
    )

st.divider()

# ==============================
# ABOUT PROJECT
# ==============================

st.subheader("🧠 About the Project")

st.write(
    """
    **Customer Segmentation System** uses the K-Means
    Clustering algorithm to divide customers into meaningful
    groups.

    The model considers:

    • Age  
    • Annual Income  
    • Spending Score  
    • Purchase Frequency  

    These segments can help businesses understand their
    customers and design more effective marketing strategies.
    """
)

st.info(
    "💡 Use the sidebar to explore Customer Segmentation, "
    "Prediction, and Business Insights."
)