
import streamlit as st
import pandas as pd
import sqlite3
import os

# ==========================================
# SUPERMARKET SALES ANALYSIS DASHBOARD
# INTERACTIVE VERSION
# ==========================================

st.set_page_config(
    page_title="Supermarket Sales Analysis System",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# PROFESSIONAL DASHBOARD STYLING
# ==========================================

st.markdown("""
<style>

.main .block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

h1 {
    font-weight: 800;
    color: #172554;
}

h2, h3 {
    font-weight: 700;
    color: #1E3A8A;
}

[data-testid="stMetric"] {
    background-color: white;
    border: 1px solid #DCE5F0;
    padding: 20px;
    border-radius: 12px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
}

[data-testid="stSidebar"] {
    background-color: #EAF0F8;
}

[data-testid="stSidebar"] h1 {
    color: #172554;
}

div[data-testid="stDataFrame"] {
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# PROJECT PATHS
# ==========================================

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

DATA_PATH = os.path.join(
    BASE_DIR, "dataset", "cleaned_supermarket_sales.csv"
)

DB_PATH = os.path.join(
    BASE_DIR, "data_warehouse", "supermarket_dw.db"
)

# ==========================================
# LOAD DATA
# ==========================================

@st.cache_data
def load_data():
    df = pd.read_csv(DATA_PATH)
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    return df

data = load_data()

# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("🛒 Supermarket Analytics")
st.sidebar.markdown("### Dashboard Navigation")

page = st.sidebar.radio(
    "Select a Page",
    [
        "Dashboard Overview",
        "Sales Analysis",
        "Customer Analysis",
        "Data Warehouse",
        "OLAP Analysis",
        "Machine Learning Analysis"
    ]
)

st.sidebar.divider()

st.sidebar.markdown("### 🔎 Interactive Filters")

# Branch filter
branch_options = sorted(data["Branch"].dropna().unique())

selected_branches = st.sidebar.multiselect(
    "Select Branch",
    options=branch_options,
    default=branch_options
)

# Product line filter
product_options = sorted(data["Product line"].dropna().unique())

selected_products = st.sidebar.multiselect(
    "Select Product Line",
    options=product_options,
    default=product_options
)

# Date filter
valid_dates = data["Date"].dropna()

if not valid_dates.empty:

    min_date = valid_dates.min().date()
    max_date = valid_dates.max().date()

    selected_dates = st.sidebar.date_input(
        "Select Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )

else:
    selected_dates = ()

# ==========================================
# APPLY FILTERS
# ==========================================

filtered_data = data.copy()

filtered_data = filtered_data[
    filtered_data["Branch"].isin(selected_branches)
]

filtered_data = filtered_data[
    filtered_data["Product line"].isin(selected_products)
]

if isinstance(selected_dates, (tuple, list)) and len(selected_dates) == 2:

    start_date, end_date = selected_dates

    filtered_data = filtered_data[
        (filtered_data["Date"].dt.date >= start_date) &
        (filtered_data["Date"].dt.date <= end_date)
    ]

st.sidebar.divider()

st.sidebar.write(
    f"Filtered Transactions: {len(filtered_data):,}"
)

# ==========================================
# CHECK FILTER RESULTS
# ==========================================

if filtered_data.empty:

    st.warning(
        "No sales records found for the selected filters. "
        "Please change your filter selections."
    )

    st.stop()

# ==========================================
# DASHBOARD OVERVIEW
# ==========================================

if page == "Dashboard Overview":

    st.title("🛒 Supermarket Sales Analysis System")

    st.write(
        "Interactive Data Mining and Data Warehousing Dashboard"
    )

    st.caption(
        "Use the sidebar filters to explore supermarket sales."
    )

    st.divider()

    # KPI calculations
    total_sales = filtered_data["Total"].sum()

    total_transactions = len(filtered_data)

    average_sales = filtered_data["Total"].mean()

    total_profit = filtered_data["gross income"].sum()

    # KPI cards
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Sales",
        f"${total_sales:,.2f}"
    )

    col2.metric(
        "Transactions",
        f"{total_transactions:,}"
    )

    col3.metric(
        "Average Transaction",
        f"${average_sales:,.2f}"
    )

    col4.metric(
        "Gross Income",
        f"${total_profit:,.2f}"
    )

    st.divider()

    # Product line sales
    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Sales by Product Line")

        product_sales = filtered_data.groupby(
            "Product line"
        )["Total"].sum().sort_values(ascending=False)

        st.bar_chart(product_sales)

    with col2:

        st.subheader("Sales by Branch")

        branch_sales = filtered_data.groupby(
            "Branch"
        )["Total"].sum()

        st.bar_chart(branch_sales)

    # Monthly sales
    st.subheader("Monthly Sales Trend")

    monthly_sales = filtered_data.groupby(
        filtered_data["Date"].dt.to_period("M").astype(str)
    )["Total"].sum()

    st.line_chart(monthly_sales)

    # Download filtered data
    st.divider()

    csv_data = filtered_data.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="⬇️ Download Filtered Sales Data",
        data=csv_data,
        file_name="filtered_supermarket_sales.csv",
        mime="text/csv"
    )

# ==========================================
# SALES ANALYSIS
# ==========================================

elif page == "Sales Analysis":

    st.title("📊 Sales Analysis")

    st.subheader("Product Line Performance")

    product_sales = filtered_data.groupby(
        "Product line"
    )["Total"].sum().sort_values(ascending=False)

    st.bar_chart(product_sales)

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Branch Performance")

        branch_sales = filtered_data.groupby(
            "Branch"
        )["Total"].sum()

        st.bar_chart(branch_sales)

    with col2:

        st.subheader("Payment Method Sales")

        payment_sales = filtered_data.groupby(
            "Payment"
        )["Total"].sum()

        st.bar_chart(payment_sales)

    st.divider()

    st.subheader("Daily Sales Trend")

    daily_sales = filtered_data.groupby(
        filtered_data["Date"].dt.date
    )["Total"].sum()

    st.line_chart(daily_sales)

    st.subheader("Sales Records")

    st.dataframe(
        filtered_data[
            ["Invoice ID", "Date", "Branch",
             "Product line", "Quantity", "Total"]
        ],
        use_container_width=True
    )

# ==========================================
# CUSTOMER ANALYSIS
# ==========================================

elif page == "Customer Analysis":

    st.title("👥 Customer Analysis")

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Gender Distribution")

        gender_count = filtered_data["Gender"].value_counts()

        st.bar_chart(gender_count)

    with col2:

        st.subheader("Customer Type")

        customer_count = filtered_data[
            "Customer type"
        ].value_counts()

        st.bar_chart(customer_count)

    st.divider()

    st.subheader("Payment Method Distribution")

    payment_count = filtered_data["Payment"].value_counts()

    st.bar_chart(payment_count)

    st.subheader("Customer Type Sales")

    customer_sales = filtered_data.groupby(
        "Customer type"
    )["Total"].sum()

    st.bar_chart(customer_sales)

# ==========================================
# DATA WAREHOUSE
# ==========================================

elif page == "Data Warehouse":

    st.title("🏢 Data Warehouse Analysis")

    if os.path.exists(DB_PATH):

        connection = sqlite3.connect(DB_PATH)

        try:

            tables = pd.read_sql_query(
                """
                SELECT name
                FROM sqlite_master
                WHERE type='table'
                AND name NOT LIKE 'sqlite_%'
                ORDER BY name
                """,
                connection
            )

            st.subheader("Warehouse Tables")

            st.dataframe(
                tables,
                use_container_width=True
            )

            st.divider()

            st.subheader("Fact Sales Records")

            fact_data = pd.read_sql_query(
                "SELECT * FROM Fact_Sales LIMIT 20",
                connection
            )

            st.dataframe(
                fact_data,
                use_container_width=True
            )

            st.info(
                "The warehouse contains the star schema "
                "created for supermarket sales analysis."
            )

        finally:
            connection.close()

    else:

        st.error("Data warehouse database not found.")

# ==========================================
# OLAP ANALYSIS
# ==========================================

elif page == "OLAP Analysis":

    st.title("📈 OLAP Analysis")
    st.write(
        "Perform Roll-up, Drill-down, Slice and Dice "
        "operations using the SQLite Data Warehouse."
    )

    if not os.path.exists(DB_PATH):
        st.error("Data warehouse database not found.")

    else:

        connection = sqlite3.connect(DB_PATH)

        try:

            # ----------------------------------
            # 1. ROLL-UP
            # ----------------------------------

            st.header("1. ROLL-UP: Year-wise and Month-wise Sales")

            rollup_year = pd.read_sql_query(
                """
                SELECT
                    d.year AS Year,
                    SUM(f.total) AS Total_Sales
                FROM Fact_Sales f
                JOIN Dim_Date d
                    ON f.date_id = d.date_id
                GROUP BY d.year
                ORDER BY d.year
                """,
                connection
            )

            st.subheader("Year-wise Sales")
            st.dataframe(rollup_year, use_container_width=True)

            rollup_month = pd.read_sql_query(
                """
                SELECT
                    d.year AS Year,
                    d.month AS Month,
                    SUM(f.total) AS Total_Sales
                FROM Fact_Sales f
                JOIN Dim_Date d
                    ON f.date_id = d.date_id
                GROUP BY d.year, d.month
                ORDER BY d.year, d.month
                """,
                connection
            )

            st.subheader("Month-wise Sales")
            st.bar_chart(
                rollup_month.set_index("Month")["Total_Sales"]
            )

            st.dataframe(rollup_month, use_container_width=True)

            st.divider()

            # ----------------------------------
            # 2. DRILL-DOWN
            # ----------------------------------

            st.header("2. DRILL-DOWN: Daily Sales")

            drill_years = rollup_year["Year"].tolist()

            selected_year = st.selectbox(
                "Choose Year for Drill-down",
                drill_years
            )

            drilldown = pd.read_sql_query(
                """
                SELECT
                    d.full_date AS Date,
                    SUM(f.total) AS Total_Sales
                FROM Fact_Sales f
                JOIN Dim_Date d
                    ON f.date_id = d.date_id
                WHERE d.year = ?
                GROUP BY d.full_date
                ORDER BY d.full_date
                """,
                connection,
                params=(int(selected_year),)
            )

            st.line_chart(
                drilldown.set_index("Date")["Total_Sales"]
            )

            st.dataframe(drilldown, use_container_width=True)

            st.divider()

            # ----------------------------------
            # 3. SLICE
            # ----------------------------------

            st.header("3. SLICE: Sales of One Branch")

            branches = pd.read_sql_query(
                """
                SELECT DISTINCT branch_name
                FROM Dim_Branch
                ORDER BY branch_name
                """,
                connection
            )["branch_name"].tolist()

            selected_branch = st.selectbox(
                "Select Branch for Slice",
                branches,
                key="slice_branch"
            )

            slice_data = pd.read_sql_query(
                """
                SELECT
                    b.branch_name AS Branch,
                    SUM(f.total) AS Total_Sales
                FROM Fact_Sales f
                JOIN Dim_Branch b
                    ON f.branch_id = b.branch_id
                WHERE b.branch_name = ?
                GROUP BY b.branch_name
                """,
                connection,
                params=(selected_branch,)
            )

            st.dataframe(slice_data, use_container_width=True)

            if not slice_data.empty:
                st.metric(
                    "Selected Branch Sales",
                    f"${slice_data.iloc[0]['Total_Sales']:,.2f}"
                )

            st.divider()

            # ----------------------------------
            # 4. DICE
            # ----------------------------------

            st.header("4. DICE: Branch and Product Analysis")

            col1, col2 = st.columns(2)

            with col1:
                dice_branch = st.selectbox(
                    "Choose Branch",
                    branches,
                    key="dice_branch"
                )

            products = pd.read_sql_query(
                """
                SELECT DISTINCT product_line
                FROM Dim_Product
                ORDER BY product_line
                """,
                connection
            )["product_line"].tolist()

            with col2:
                dice_products = st.multiselect(
                    "Choose Product Lines",
                    products,
                    default=products[:2]
                )

            if dice_products:

                placeholders = ",".join(
                    ["?"] * len(dice_products)
                )

                dice_query = f"""
                    SELECT
                        b.branch_name AS Branch,
                        p.product_line AS Product_Line,
                        SUM(f.total) AS Total_Sales
                    FROM Fact_Sales f
                    JOIN Dim_Branch b
                        ON f.branch_id = b.branch_id
                    JOIN Dim_Product p
                        ON f.product_id = p.product_id
                    WHERE b.branch_name = ?
                    AND p.product_line IN ({placeholders})
                    GROUP BY b.branch_name, p.product_line
                    ORDER BY Total_Sales DESC
                """

                dice_data = pd.read_sql_query(
                    dice_query,
                    connection,
                    params=[dice_branch] + dice_products
                )

                st.subheader("Dice Results")

                st.dataframe(
                    dice_data,
                    use_container_width=True
                )

                if not dice_data.empty:
                    st.bar_chart(
                        dice_data.set_index("Product_Line")["Total_Sales"]
                    )
                else:
                    st.info("No records found for this selection.")

            else:
                st.info("Select at least one product line.")

        finally:
            connection.close()

# ==========================================
# MACHINE LEARNING ANALYSIS
# ==========================================

elif page == "Machine Learning Analysis":

    st.title("🤖 Machine Learning Analysis")

    st.write(
        "Explore the machine learning experiments "
        "performed on the supermarket sales dataset."
    )

    st.divider()

    # --------------------------------------
    # 1. K-MEANS CLUSTERING
    # --------------------------------------

    st.header("1. K-Means Transaction Clustering")

    CLUSTER_PATH = os.path.join(
        BASE_DIR,
        "dataset",
        "clustered_supermarket_sales.csv"
    )

    CLUSTER_IMAGE = os.path.join(
        BASE_DIR,
        "models",
        "transaction_clusters.png"
    )

    if os.path.exists(CLUSTER_PATH):

        cluster_data = pd.read_csv(CLUSTER_PATH)

        if "Cluster" in cluster_data.columns:

            cluster_counts = (
                cluster_data["Cluster"]
                .value_counts()
                .sort_index()
            )

            col1, col2 = st.columns(2)

            col1.metric(
                "Number of Clusters",
                cluster_data["Cluster"].nunique()
            )

            col2.metric(
                "Total Transactions Clustered",
                len(cluster_data)
            )

            st.subheader("Transactions in Each Cluster")

            st.bar_chart(cluster_counts)

            feature_columns = [
                "Unit price",
                "Quantity",
                "Total",
                "gross income",
                "Rating"
            ]

            available_features = [
                col for col in feature_columns
                if col in cluster_data.columns
            ]

            if available_features:

                st.subheader("Average Values in Each Cluster")

                cluster_summary = cluster_data.groupby(
                    "Cluster"
                )[available_features].mean().round(2)

                st.dataframe(
                    cluster_summary,
                    use_container_width=True
                )

            if os.path.exists(CLUSTER_IMAGE):

                st.subheader("Cluster Visualization")

                st.image(
                    CLUSTER_IMAGE,
                    use_container_width=True
                )

            st.info(
                "Silhouette Score: 0.3671 | "
                "Selected number of clusters: 2. "
                "This is transaction clustering, not individual "
                "customer segmentation."
            )

        else:
            st.warning(
                "The Cluster column was not found in the CSV."
            )

    else:
        st.warning(
            "Clustered dataset not found. "
            "Run models/transaction_clustering.py first."
        )

    st.divider()

    # --------------------------------------
    # 2. CLASSIFICATION MODELS
    # --------------------------------------

    st.header("2. Classification Model Comparison")

    model_results = pd.DataFrame({
        "Algorithm": [
            "Random Forest",
            "Improved Random Forest",
            "Decision Tree"
        ],
        "Accuracy (%)": [
            14.00,
            13.50,
            13.00
        ]
    })

    st.dataframe(
        model_results,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Classification Accuracy Comparison")

    st.bar_chart(
        model_results.set_index("Algorithm")
    )

    st.warning(
        "These classification models achieved low accuracy. "
        "They did not reliably predict the product line. "
        "The results are reported honestly rather than "
        "presented as successful predictors."
    )

    st.divider()

    # --------------------------------------
    # 3. LINEAR REGRESSION
    # --------------------------------------

    st.header("3. Linear Regression")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("R² Score", "1.0000")
    col2.metric("MAE", "0.0000")
    col3.metric("MSE", "0.0000")
    col4.metric("RMSE", "0.0000")

    st.subheader("Actual vs Predicted Sales")

    REGRESSION_IMAGE = os.path.join(
        BASE_DIR,
        "models",
        "linear_regression_actual_vs_predicted.png"
    )

    RESIDUAL_IMAGE = os.path.join(
        BASE_DIR,
        "models",
        "linear_regression_residuals.png"
    )

    if os.path.exists(REGRESSION_IMAGE):

        st.image(
            REGRESSION_IMAGE,
            use_container_width=True
        )

    else:
        st.info(
            "Actual vs Predicted visualization not found."
        )

    st.subheader("Residual Plot")

    if os.path.exists(RESIDUAL_IMAGE):

        st.image(
            RESIDUAL_IMAGE,
            use_container_width=True
        )

    else:
        st.info("Residual visualization not found.")

    st.warning(
        "Important: Linear Regression learned the existing "
        "relationship Total = Unit price × Quantity × 1.05. "
        "Therefore, the R² score of 1.0000 does not demonstrate "
        "future-sales forecasting ability."
    )

    st.divider()

    # --------------------------------------
    # 4. MODEL SUMMARY
    # --------------------------------------

    st.header("4. Overall Model Summary")

    summary = pd.DataFrame({
        "Algorithm": [
            "K-Means Clustering",
            "Random Forest",
            "Improved Random Forest",
            "Decision Tree",
            "Linear Regression"
        ],
        "Evaluation": [
            "Silhouette Score",
            "Accuracy",
            "Accuracy",
            "Accuracy",
            "R² Score"
        ],
        "Result": [
            "0.3671",
            "14.00%",
            "13.50%",
            "13.00%",
            "1.0000"
        ]
    })

    st.dataframe(
        summary,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Results are based on the experiments performed "
        "using the supermarket sales dataset."
    )



# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "Supermarket Sales Analysis System | "
    "Data Mining and Data Warehousing Project"
)
