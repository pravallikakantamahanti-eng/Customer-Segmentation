import streamlit as st

# ==========================================
# PAGE CONFIGURATION
# ==========================================
st.set_page_config(
    page_title="SegmentIQ | Customer Intelligence",
    page_icon="⟡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# CUSTOM CSS
# ==========================================
st.html("""
<style>

/* Background */
.stApp {
    background: linear-gradient(
        135deg,
        #EDE9FE 0%,
        #E0E7FF 45%,
        #FCE7F3 100%
    );
    background-attachment: fixed;
}

/* Transparent content */
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stMainBlockContainer"] {
    background: transparent !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #DDD6FE 0%,
        #E0E7FF 50%,
        #F5D0FE 100%
    ) !important;
}

/* Typography */
h1 {
    color: #3B327A !important;
}

h2 {
    color: #4C3F91 !important;
}

h3 {
    color: #5B4BB7 !important;
}

/* Buttons */
.stButton > button,
.stDownloadButton > button {
    border-radius: 12px !important;
    font-weight: 600 !important;
    transition: 0.2s ease-in-out;
}

.stButton > button:hover {
    border-color: #8B5CF6 !important;
    color: #6D28D9 !important;
}

/* Dataframes */
[data-testid="stDataFrame"] {
    border-radius: 14px;
    overflow: hidden;
}

/* Dividers */
hr {
    border-color: rgba(91, 75, 183, 0.25) !important;
}

/* Spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

</style>
""")

# ==========================================
# SIDEBAR BRANDING
# ==========================================
with st.sidebar:
    st.markdown("# ⟡ SegmentIQ")
    st.caption("Customer Intelligence Platform")
    st.divider()

    st.markdown("### Navigation")
    st.write("Choose a page from the navigation menu to explore.")

    st.divider()
    st.caption("Machine Learning  /  Customer Analytics")

# ==========================================
# HOME PAGE
# ==========================================
st.title("⟡ SegmentIQ")

st.subheader("Customer Segmentation & Business Intelligence")

st.markdown("""
Welcome to **SegmentIQ** — an interactive machine learning platform
designed to uncover customer behavior patterns and transform data
into meaningful business insights.
""")

st.divider()

# ==========================================
# INTRODUCTION
# ==========================================
st.markdown("## Understand your customers better")

st.markdown("""
Customer segmentation helps businesses identify groups of customers
with similar characteristics, spending patterns, and behavior.

Explore customer data, discover meaningful segments, predict group
membership, and understand how these insights can support smarter
marketing and business decisions.
""")

# ==========================================
# FEATURE SECTIONS
# ==========================================
st.markdown("## Explore the platform")

col1, col2 = st.columns(2, gap="large")

with col1:

    with st.container(border=True):
        st.markdown("### ⟡ Dashboard")
        st.write("""
        Explore key customer metrics, dataset summaries,
        and an overview of customer behavior.
        """)
        st.page_link(
    "pages/1_Dashboard.py",
    label="Explore Dashboard"
)

    with st.container(border=True):
        st.markdown("### ◈ Customer Segmentation")
        st.write("""
        Identify groups of customers with similar characteristics
        using machine learning clustering techniques.
        """)
        st.page_link(
            "pages/2_Segmentation.py",
            label="Explore Segments",
        )

with col2:

    with st.container(border=True):
        st.markdown("### ⌁ Customer Prediction")
        st.write("""
        Analyze customer characteristics to estimate which
        segment a new customer may belong to.
        """)
        st.page_link(
            "pages/3_Prediction.py",
            label="Try Prediction",
        )

    with st.container(border=True):
        st.markdown("### ⌖ Business Insights")
        st.write("""
        Interpret customer segment characteristics and explore
        practical marketing strategies for each group.
        """)
        st.page_link(
            "pages/4_Business_Insights.py",
            label="View Insights",
        )

# ==========================================
# HOW IT WORKS
# ==========================================
st.divider()

st.markdown("## How it works")

step1, step2, step3 = st.columns(3)

with step1:
    st.markdown("### ① Data")
    st.write("""
    Customer data provides the features used
    to understand behavior and characteristics.
    """)

with step2:
    st.markdown("### ② Machine Learning")
    st.write("""
    K-Means clustering identifies groups
    with similar customer patterns.
    """)

with step3:
    st.markdown("### ③ Insights")
    st.write("""
    The resulting segments help interpret patterns
    and support business decisions.
    """)

# ==========================================
# FOOTER
# ==========================================
st.divider()

st.caption(
    "SegmentIQ  /  Machine Learning Based Customer Analytics"
)
