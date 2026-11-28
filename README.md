# 👥 Customer Segmentation System

An AI-powered customer segmentation web application that uses **K-Means Clustering** to group customers based on their demographic and purchasing behavior.

## 📌 Project Overview

Businesses have customers with different purchasing patterns. Treating every customer in the same way can lead to ineffective marketing strategies.

This project analyzes customer information and automatically divides customers into meaningful groups using Machine Learning.

The system provides:

* 📊 Customer dashboard
* 🎯 K-Means customer segmentation
* 🔮 New customer segment prediction
* 💡 Business insights and recommendations
* 📥 Downloadable segmentation results

## 🎯 Objectives

* Identify different types of customers.
* Analyze customer purchasing behavior.
* Group similar customers using K-Means Clustering.
* Predict the segment of a new customer.
* Provide useful business recommendations.
* Help businesses create targeted marketing strategies.

## 🧠 Machine Learning Algorithm

### K-Means Clustering

K-Means is an **unsupervised Machine Learning algorithm** that groups similar data points into clusters.

In this project, customers are grouped using:

1. Age
2. Annual Income
3. Spending Score
4. Purchase Frequency

Before clustering, the features are standardized using `StandardScaler` so that features with different numerical scales do not unfairly dominate the clustering process.

## 🏷️ Customer Segments

The system identifies three major customer groups:

### ⭐ High Value Customers

Customers with relatively high spending and purchasing frequency.

**Recommended strategy:**

* Loyalty programs
* Premium products
* Exclusive offers
* Personalized recommendations

### 👥 Moderate Customers

Customers with moderate purchasing activity.

**Recommended strategy:**

* Personalized promotions
* Product recommendations
* Targeted discounts

### 🔄 Low Engagement Customers

Customers with relatively low spending and purchasing frequency.

**Recommended strategy:**

* Re-engagement campaigns
* Special discounts
* Personalized offers

## 🖥️ Application Pages

### 📊 Dashboard

Provides an overview of the customer dataset, including:

* Total customers
* Average income
* Average spending score
* Average purchase frequency
* Customer data
* Income and spending visualizations

### 🎯 Segmentation

Performs K-Means clustering and displays:

* Customer clusters
* Segment summary
* Segment distribution
* Income vs Spending visualization
* Customer segmentation results

The segmented dataset can also be downloaded as a CSV file.

### 🔮 Prediction

Allows users to enter:

* Age
* Annual Income
* Spending Score
* Purchase Frequency

The system then predicts the customer's segment.

### 💡 Business Insights

Provides recommendations for each customer segment to help businesses design targeted marketing strategies.

## 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Streamlit
* Jupyter Notebook
* Git & GitHub

## 📂 Project Structure

```text
Customer-Segmentation-System/
│
├── README.md
├── app.py
│
├── pages/
│   ├── 1_Dashboard.py
│   ├── 2_Segmentation.py
│   ├── 3_Prediction.py
│   └── 4_Business_Insights.py
│
└── data/
    ├── customers.csv
    └── customer_segmentation.ipynb
```

## ⚙️ Installation

Clone or download the project and open the project folder in VS Code.

Create/activate a Python virtual environment if needed.

Install the required libraries:

```bash
pip install pandas numpy scikit-learn streamlit
```

## ▶️ Run the Application

Open the terminal in the project directory:

```bash
python -m streamlit run app.py
```

The Streamlit application will open in your browser.

## 🔄 Project Workflow

```text
Customer Dataset
       ↓
Data Preprocessing
       ↓
Feature Selection
       ↓
Feature Scaling
       ↓
K-Means Clustering
       ↓
Customer Segmentation
       ↓
Visualization
       ↓
Business Insights
       ↓
New Customer Prediction
```

## 🚀 Future Scope

The project can be further improved by:

* Using larger real-world customer datasets.
* Automatically selecting the optimal number of clusters.
* Adding additional customer behavior features.
* Comparing K-Means with other clustering algorithms.
* Adding authentication and user management.
* Deploying the application online.
* Adding real-time business analytics.

## 👩‍💻 Project Author

**Pravallika**

B.Tech — Computer Science & Engineering (AI & ML)

---

⭐ This project was developed as a Machine Learning mini-project to demonstrate customer segmentation, data analysis, and interactive web application development using Python and Streamlit.
