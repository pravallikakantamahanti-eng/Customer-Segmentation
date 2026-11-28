# Customer Segmentation System

A Machine Learning project that groups customers based on their purchasing behaviour, income and spending patterns using **K-Means Clustering**.

## About the Project

Understanding customers is important for every business. Different customers have different spending habits, income levels and purchasing behaviour.

This project uses unsupervised machine learning to identify customer groups and help businesses understand their customers better.

The application is built using Python and Streamlit, with an interactive dashboard to explore customer segments and their characteristics.

## Features

- **Dashboard:** View customer data and overall statistics.
- **Customer Segmentation:** Group customers using the K-Means clustering algorithm.
- **Prediction:** Explore customer segments using input features.
- **Business Insights:** Understand customer behaviour and spending patterns.
- **Data Visualization:** View charts and graphs to understand different customer groups.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Matplotlib
- Seaborn

## Machine Learning Algorithm

**K-Means Clustering**

K-Means is an unsupervised machine learning algorithm that divides data into different clusters based on similarities.

In this project:
1. Customer data is loaded and explored.
2. Relevant features are selected.
3. Data is standardized using StandardScaler.
4. K-Means clustering is applied.
5. Customers are grouped based on their characteristics.
6. The results are displayed through visualizations.

The project considers features such as:
- Age
- Annual Income
- Spending Score
- Purchase Frequency

## Project Structure

```text
Customer-Segmentation-System/
│
├── app.py
├── requirements.txt
│
├── .streamlit/
│   └── config.toml
│
├── data/
│   └── customers.csv
│
├── pages/
│   ├── 1_Dashboard.py
│   ├── 2_Segmentation.py
│   ├── 3_Prediction.py
│   └── 4_Business_Insights.py
│
└── README.md
```

## Installation and Setup

Follow these steps to run the project on your local machine.

**1. Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_LINK
```

**2. Navigate to the project folder**

```bash
cd Customer-Segmentation-System
```

**3. Create a virtual environment (optional)**

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

**4. Install the required libraries**

```bash
pip install -r requirements.txt
```

**5. Run the Streamlit application**

```bash
streamlit run app.py
```

The application will open in your browser.

## Project Objective

The main objective of this project is to understand customer purchasing patterns through machine learning and data visualization.

It demonstrates how clustering can help businesses identify different customer groups and make better marketing decisions.

## Learning Outcomes

Through this project, I explored:

- Data preprocessing and feature selection.
- Exploratory Data Analysis (EDA).
- Feature scaling using StandardScaler.
- K-Means clustering.
- Data visualization.
- Building interactive applications using Streamlit.

## Future Improvements

- Deploy the application online.
- Experiment with additional clustering algorithms.
- Improve customer segmentation with more features.
- Add more business recommendations.

## Author

**Pravallika Kantamahanti**

B.Tech Computer Science and Engineering (AIML)

This project is part of my learning journey in Machine Learning and Artificial Intelligence.

If you find this project useful, feel free to explore the code and learn from it!

**Thank you for visiting my project!**
