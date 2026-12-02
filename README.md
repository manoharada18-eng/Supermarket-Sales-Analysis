# 🛒 Supermarket Sales Analysis System

## 📌 Project Overview

The **Supermarket Sales Analysis System** is a data analytics and data warehousing project developed using Python, SQLite, Machine Learning, and Streamlit.

The system analyzes supermarket transaction data to identify sales patterns, understand customer purchasing behaviour, perform multidimensional analysis, and generate meaningful business insights through an interactive dashboard.

## 🎯 Project Objectives

- Analyze supermarket sales and revenue.
- Clean and preprocess raw sales data.
- Design and implement a Star Schema data warehouse.
- Perform OLAP operations for multidimensional analysis.
- Apply Machine Learning algorithms to transaction data.
- Visualize sales trends and analytical results.
- Develop an interactive dashboard using Streamlit.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data processing |
| NumPy | Numerical operations |
| SQLite | Data warehouse database |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Machine Learning |
| Streamlit | Interactive dashboard |

## 📂 Project Structure

```text
Supermarket_Sales_Analysis/
│
├── analysis/
│   ├── basic_analysis.py
│   └── visualization.py
│
├── dashboard/
│   └── app.py
│
├── data_warehouse/
│   ├── create_star_schema.py
│   ├── create_warehouse.py
│   ├── load_data.py
│   ├── olap_analysis.py
│   └── supermarket_dw.db
│
├── dataset/
│
├── models/
│   ├── transaction_clustering.py
│   ├── linear_regression.py
│   ├── random_forest_classification.py
│   └── decision_tree_classification.py
│
├── preprocessing/
│   └── clean_data.py
│
├── main.py
└── README.md
```
## 📸 Dashboard Preview

![Supermarket Sales Dashboard](screenshots/dashboard.png)

## 📊 Key Project Modules

### 1. Data Preprocessing
- Load the supermarket sales dataset.
- Handle data cleaning and preprocessing.
- Prepare data for analysis and modelling.

### 2. Data Warehouse
Implemented a Star Schema using SQLite.

**Dimension tables:**
- Dim_Branch
- Dim_Customer
- Dim_Date
- Dim_Payment
- Dim_Product

**Fact table:**
- Fact_Sales

### 3. OLAP Analysis
Performed multidimensional data analysis using:
- Roll-up
- Drill-down
- Sales analysis by month and year
- Product-line sales analysis

### 4. Machine Learning
Implemented machine learning experiments:
- K-Means Clustering
- Random Forest Classification
- Decision Tree Classification
- Linear Regression

### 5. Interactive Dashboard
Developed a Streamlit dashboard to present sales analysis and visualizations interactively.

## 📈 Dataset Information

The project uses a supermarket sales dataset containing 1,000 transaction records and 17 attributes.

Some important attributes include:
- Branch
- City
- Customer Type
- Gender
- Product Line
- Unit Price
- Quantity
- Total
- Date
- Payment
- Rating

## 🚀 How to Run the Project

### Step 1: Clone the repository

```bash
git clone https://github.com/manoharada18-eng/Supermarket-Sales-Analysis.git
```

### Step 2: Open the project folder

```bash
cd Supermarket-Sales-Analysis
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the dashboard

```bash
streamlit run dashboard/app.py
```

The application will open in your browser.

## 🗄️ Database

SQLite is used to implement the data warehouse with a Star Schema design consisting of dimension tables and a fact table.

## 👨‍💻 Author

**Manohara D A**

GitHub: https://github.com/manoharada18-eng

## 📜 License

This project is developed for academic and educational purposes.