
import streamlit as st
import pandas as pd
import plotly.express as px

from pathlib import Path
from datetime import timedelta


# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Global Superstore BI Dashboard",
    page_icon="🛍️",
    layout="wide"
)


# =====================================================
# 2. PROFESSIONAL DASHBOARD STYLE
# =====================================================

st.markdown("""
<style>

    .stApp {
        background-color: #F1F5F9;
        color: #0F172A;
    }

    [data-testid="stHeader"] {
        background-color: #F1F5F9;
    }

    [data-testid="stSidebar"] {
        background-color: #FFFFFF;
        border-right: 1px solid #CBD5E1;
    }

    [data-testid="stSidebar"] * {
        color: #0F172A;
    }

    h1, h2, h3 {
        color: #172554 !important;
        font-weight: 700;
    }

    p, label {
        color: #1E293B;
    }

    [data-testid="stCaptionContainer"] {
        color: #475569 !important;
    }

    [data-testid="stMetric"] {
        background-color: #FFFFFF;
        border: 1px solid #CBD5E1;
        padding: 16px 12px;
        border-radius: 12px;
        min-height: 125px;
        box-shadow: 0 2px 6px rgba(15, 23, 42, 0.06);
    }

    [data-testid="stMetricLabel"] {
        color: #334155 !important;
        font-size: 14px !important;
        font-weight: 600;
    }

    [data-testid="stMetricValue"] {
        color: #1D4ED8 !important;
        font-size: clamp(1.15rem, 1.7vw, 1.65rem) !important;
        font-weight: 800 !important;
    }

    [data-testid="stMetricValue"] > div {
        white-space: nowrap;
    }

    [data-testid="stMetricDelta"] {
        font-size: 12px !important;
        font-weight: 600;
    }

    div[data-testid="stPlotlyChart"] {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        padding: 8px;
        box-shadow: 0 2px 6px rgba(15, 23, 42, 0.04);
    }

    div[data-testid="stDownloadButton"] button {
        background-color: #2563EB;
        color: #FFFFFF;
        border: none;
        border-radius: 8px;
        font-weight: 600;
    }

    div[data-testid="stDownloadButton"] button:hover {
        background-color: #1D4ED8;
        color: #FFFFFF;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

</style>
""", unsafe_allow_html=True)


# =====================================================
# 3. PLOTLY CHART STYLE
# =====================================================

def improve_chart_readability(fig):

    fig.update_layout(

        template="plotly_white",

        paper_bgcolor="#FFFFFF",

        plot_bgcolor="#FFFFFF",

        font=dict(
            family="Arial, sans-serif",
            size=14,
            color="#0F172A"
        ),

        title=dict(
            font=dict(
                size=18,
                color="#0F172A"
            ),
            x=0.02,
            xanchor="left"
        ),

        legend=dict(
            font=dict(
                size=13,
                color="#1E293B"
            ),
            bgcolor="rgba(255,255,255,0.85)"
        ),

        hoverlabel=dict(
            bgcolor="#0F172A",
            font=dict(
                color="#FFFFFF",
                size=13
            )
        ),

        margin=dict(
            l=55,
            r=35,
            t=70,
            b=55
        )

    )

    fig.update_xaxes(

        tickfont=dict(
            size=12,
            color="#334155"
        ),

        title_font=dict(
            size=13,
            color="#0F172A"
        ),

        gridcolor="#E2E8F0",

        linecolor="#64748B",

        zerolinecolor="#CBD5E1",

        automargin=True

    )

    fig.update_yaxes(

        tickfont=dict(
            size=12,
            color="#334155"
        ),

        title_font=dict(
            size=13,
            color="#0F172A"
        ),

        gridcolor="#E2E8F0",

        linecolor="#64748B",

        zerolinecolor="#CBD5E1",

        automargin=True

    )

    return fig


# =====================================================
# 4. DATASET PATH
# =====================================================

BASE_DIR = Path(__file__).resolve().parent

DATA_PATH = (
    BASE_DIR
    / "data"
    / "global_superstore_cleaned.csv"
)


# =====================================================
# 5. LOAD AND PREPARE DATA
# =====================================================

@st.cache_data(show_spinner="Loading dataset...")

def load_data(file_path):

    data = pd.read_csv(
        file_path,
        encoding="utf-8-sig"
    )

    required_columns = [

        "Order ID",
        "Order Date",
        "Region",
        "Category",
        "Segment",
        "Market",
        "Sales",
        "Profit",
        "Quantity",
        "Product ID",
        "Product Name",
        "Sub-Category"

    ]

    missing_columns = [

        column
        for column in required_columns
        if column not in data.columns

    ]

    if missing_columns:

        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    data["Order Date"] = pd.to_datetime(
        data["Order Date"],
        errors="coerce"
    )

    data = data.dropna(
        subset=["Order Date"]
    ).copy()

    if data.empty:

        raise ValueError(
            "The dataset contains no valid order dates."
        )

    numeric_columns = [

        "Sales",
        "Profit",
        "Quantity",
        "Discount",
        "Shipping Cost"

    ]

    for column in numeric_columns:

        if column in data.columns:

            data[column] = pd.to_numeric(
                data[column],
                errors="coerce"
            ).fillna(0)

    data["Order Month"] = (

        data["Order Date"]
        .dt.to_period("M")
        .dt.to_timestamp()

    )

    return data


# Check Dataset File

if not DATA_PATH.exists():

    st.error(
        "Dataset file not found. "
        "Please check the data folder."
    )

    st.stop()


try:

    df = load_data(str(DATA_PATH))

except Exception as error:

    st.error(
        f"Dataset loading error: {error}"
    )

    st.stop()


# =====================================================
# 6. DASHBOARD HEADER
# =====================================================

st.title(
    "🛍️ Global Superstore Dashboard"
)

st.markdown(
    "### Retail Sales & Profitability Analysis"
)

st.caption(
    "Interactive Business Intelligence Dashboard "
    "for Sales, Products, Customers and Regions."
)

st.divider()


# =====================================================
# 7. SIDEBAR FILTERS
# =====================================================

st.sidebar.title(
    "Dashboard Filters"
)

st.sidebar.markdown(
    "Customize your analysis using the filters below."
)


# DATE FILTER

min_date = df["Order Date"].min().date()

max_date = df["Order Date"].max().date()

default_start = max(
    min_date,
    max_date - timedelta(days=364)
)

selected_dates = st.sidebar.date_input(

    "Order Date Range",

    value=(default_start, max_date),

    min_value=min_date,

    max_value=max_date

)


if isinstance(selected_dates, (tuple, list)):

    if len(selected_dates) == 2:

        start_date, end_date = selected_dates

    elif len(selected_dates) == 1:

        start_date = selected_dates[0]

        end_date = selected_dates[0]

    else:

        start_date = default_start

        end_date = max_date

else:

    start_date = selected_dates

    end_date = selected_dates


if start_date > end_date:

    start_date, end_date = end_date, start_date


# REGION FILTER

regions = sorted(
    df["Region"].dropna().unique().tolist()
)

selected_region = st.sidebar.selectbox(

    "Select Region",

    ["All"] + regions

)


# CATEGORY FILTER

categories = sorted(
    df["Category"].dropna().unique().tolist()
)

selected_categories = st.sidebar.multiselect(

    "Select Categories",

    categories,

    default=categories

)


# CUSTOMER SEGMENT FILTER

segments = sorted(
    df["Segment"].dropna().unique().tolist()
)

selected_segment = st.sidebar.selectbox(

    "Select Customer Segment",

    ["All"] + segments

)


# MARKET FILTER

markets = sorted(
    df["Market"].dropna().unique().tolist()
)

selected_market = st.sidebar.selectbox(

    "Select Market",

    ["All"] + markets

)


# =====================================================
# 8. APPLY SIDEBAR FILTERS
# =====================================================

def apply_filters(

    data,

    start,

    end,

    region,

    category_list,

    segment,

    market

):

    start_timestamp = pd.Timestamp(start)

    end_exclusive = (

        pd.Timestamp(end)
        + pd.Timedelta(days=1)

    )

    mask = (

        (data["Order Date"] >= start_timestamp)

        &

        (data["Order Date"] < end_exclusive)

    )

    if region != "All":

        mask &= (
            data["Region"] == region
        )

    mask &= data["Category"].isin(
        category_list
    )

    if segment != "All":

        mask &= (
            data["Segment"] == segment
        )

    if market != "All":

        mask &= (
            data["Market"] == market
        )

    return data.loc[mask].copy()


filtered_df = apply_filters(

    df,

    start_date,

    end_date,

    selected_region,

    selected_categories,

    selected_segment,

    selected_market

)


# EMPTY STATE HANDLING

if filtered_df.empty:

    st.warning(
        "No data found for the selected filters."
    )

    st.info(
        "Try selecting another date range "
        "or changing the filters."
    )

    st.stop()


st.success(

    f"Analysis contains {len(filtered_df):,} records."

)


# =====================================================
# 9. PREVIOUS PERIOD COMPARISON
# =====================================================

period_days = (

    end_date - start_date

).days + 1


previous_start = (

    start_date
    - timedelta(days=period_days)

)


previous_end = (

    start_date
    - timedelta(days=1)

)


previous_df = apply_filters(

    df,

    previous_start,

    previous_end,

    selected_region,

    selected_categories,

    selected_segment,

    selected_market

)


# =====================================================
# 10. KPI CALCULATIONS
# =====================================================

def calculate_metrics(data):

    total_sales = data["Sales"].sum()

    total_profit = data["Profit"].sum()

    total_orders = data["Order ID"].nunique()

    total_quantity = data["Quantity"].sum()

    profit_margin = (

        total_profit / total_sales * 100

        if total_sales != 0

        else 0

    )

    return {

        "Sales": total_sales,

        "Profit": total_profit,

        "Orders": total_orders,

        "Quantity": total_quantity,

        "Margin": profit_margin

    }


current = calculate_metrics(filtered_df)

previous = calculate_metrics(previous_df)


def percentage_delta(current_value, previous_value):

    if abs(previous_value) < 0.000001:

        return None

    change = (

        (current_value - previous_value)

        / abs(previous_value)

    ) * 100

    return f"{change:+.1f}%"


def compact_number(value):

    value = float(value)

    if abs(value) >= 1_000_000:

        return f"{value / 1_000_000:,.2f}M"

    elif abs(value) >= 1_000:

        return f"{value / 1_000:,.1f}K"

    else:

        return f"{value:,.0f}"


# MARGIN DELTA

if previous_df.empty:

    margin_delta = None

else:

    margin_difference = (

        current["Margin"] - previous["Margin"]

    )

    margin_delta = (

        f"{margin_difference:+.2f} pp"

    )


# =====================================================
# 11. EXECUTIVE KPI CARDS
# =====================================================

st.subheader(
    "Executive Performance Overview"
)

col1, col2, col3, col4, col5 = st.columns(5)


with col1:

    st.metric(

        "Total Sales",

        compact_number(current["Sales"]),

        delta=percentage_delta(
            current["Sales"],
            previous["Sales"]
        )

    )


with col2:

    st.metric(

        "Total Profit",

        compact_number(current["Profit"]),

        delta=percentage_delta(
            current["Profit"],
            previous["Profit"]
        )

    )


with col3:

    st.metric(

        "Total Orders",

        compact_number(current["Orders"]),

        delta=percentage_delta(
            current["Orders"],
            previous["Orders"]
        )

    )


with col4:

    st.metric(

        "Units Sold",

        compact_number(current["Quantity"]),

        delta=percentage_delta(
            current["Quantity"],
            previous["Quantity"]
        )

    )


with col5:

    st.metric(

        "Profit Margin",

        f"{current['Margin']:.2f}%",

        delta=margin_delta

    )


st.caption(

    "KPI changes are compared with the previous period "
    "of equal length. Margin change is shown in percentage points."

)

st.divider()


# =====================================================
# 12. DATA AGGREGATION FOR CHARTS
# =====================================================

# MONTHLY DATA

monthly_data = (

    filtered_df

    .groupby(
        "Order Month",
        as_index=False
    )

    .agg(

        Sales=("Sales", "sum"),

        Profit=("Profit", "sum")

    )

)


# CATEGORY DATA

category_data = (

    filtered_df

    .groupby(
        "Category",
        as_index=False
    )

    .agg(

        Sales=("Sales", "sum"),

        Profit=("Profit", "sum"),

        Quantity=("Quantity", "sum")

    )

    .sort_values(
        "Sales",
        ascending=False
    )

)


# REGION DATA

region_data = (

    filtered_df

    .groupby(
        "Region",
        as_index=False
    )

    .agg(

        Sales=("Sales", "sum"),

        Profit=("Profit", "sum")

    )

    .sort_values(
        "Sales",
        ascending=False
    )

)


# PRODUCT DATA

product_data = (

    filtered_df

    .groupby(

        [
            "Product ID",
            "Product Name",
            "Category",
            "Sub-Category"
        ],

        as_index=False

    )

    .agg(

        Sales=("Sales", "sum"),

        Profit=("Profit", "sum"),

        Quantity=("Quantity", "sum")

    )

    .sort_values(
        "Sales",
        ascending=False
    )

    .head(1200)

)


# =====================================================
# 13. INTERACTIVE SALES ANALYTICS
# =====================================================

st.subheader(
    "Interactive Sales Analytics"
)

tab1, tab2, tab3 = st.tabs(

    [

        "Sales Trends",

        "Category & Region",

        "Relationship & Drill-Down"

    ]

)


# =====================================================
# TAB 1: TREND ANALYSIS
# =====================================================

with tab1:

    left, right = st.columns(2)


    # MONTHLY SALES TREND

    with left:

        sales_fig = px.line(

            monthly_data,

            x="Order Month",

            y="Sales",

            markers=True,

            title="Monthly Sales Trend",

            color_discrete_sequence=[
                "#2563EB"
            ]

        )

        sales_fig.update_traces(

            line=dict(width=3),

            marker=dict(size=7)

        )

        sales_fig.update_layout(
            hovermode="x unified"
        )

        sales_fig = improve_chart_readability(
            sales_fig
        )

        st.plotly_chart(

            sales_fig,

            use_container_width=True

        )


    # MONTHLY PROFIT TREND

    with right:

        profit_fig = px.line(

            monthly_data,

            x="Order Month",

            y="Profit",

            markers=True,

            title="Monthly Profit Trend",

            color_discrete_sequence=[
                "#059669"
            ]

        )

        profit_fig.update_traces(

            line=dict(width=3),

            marker=dict(size=7)

        )

        profit_fig.update_layout(
            hovermode="x unified"
        )

        profit_fig = improve_chart_readability(
            profit_fig
        )

        st.plotly_chart(

            profit_fig,

            use_container_width=True

        )


# =====================================================
# TAB 2: CATEGORY & REGION COMPARISON
# =====================================================

with tab2:

    left, right = st.columns(2)


    # SALES BY CATEGORY

    with left:

        category_fig = px.bar(

            category_data,

            x="Category",

            y="Sales",

            color="Category",

            hover_data=[
                "Profit",
                "Quantity"
            ],

            title="Sales by Product Category",

            color_discrete_map={

                "Furniture": "#0EA5E9",

                "Office Supplies": "#F59E0B",

                "Technology": "#2563EB"

            }

        )

        category_fig.update_traces(
            marker_line_width=0
        )

        category_fig = improve_chart_readability(
            category_fig
        )

        st.plotly_chart(

            category_fig,

            use_container_width=True

        )


    # TOP 10 REGIONS BY SALES

    with right:

        top_regions = (

            region_data

            .nlargest(10, "Sales")

            .sort_values(
                "Sales",
                ascending=True
            )

        )

        region_fig = px.bar(

            top_regions,

            x="Sales",

            y="Region",

            orientation="h",

            color="Sales",

            color_continuous_scale=[

                "#DBEAFE",

                "#60A5FA",

                "#1D4ED8",

                "#0F3B82"

            ],

            title="Top 10 Regions by Sales"

        )

        region_fig = improve_chart_readability(
            region_fig
        )

        st.plotly_chart(

            region_fig,

            use_container_width=True

        )


# =====================================================
# TAB 3: RELATIONSHIP & DRILL-DOWN
# =====================================================

with tab3:

    st.markdown(
        "#### Relationship Between Sales and Profit"
    )


    # PRODUCT SALES VS PROFIT

    scatter_fig = px.scatter(

        product_data,

        x="Sales",

        y="Profit",

        color="Category",

        size="Quantity",

        hover_name="Product Name",

        hover_data=[
            "Sub-Category"
        ],

        title="Product Sales vs Profit Relationship",

        size_max=22,

        color_discrete_map={

            "Technology": "#2563EB",

            "Office Supplies": "#0EA5E9",

            "Furniture": "#F97316"

        }

    )

    scatter_fig = improve_chart_readability(
        scatter_fig
    )

    st.plotly_chart(

        scatter_fig,

        use_container_width=True

    )


    st.divider()

    st.markdown(
        "#### Product Category Drill-Down"
    )


    # CATEGORY SELECTION

    drill_categories = sorted(

        filtered_df["Category"]
        .dropna()
        .unique()
        .tolist()

    )

    selected_drill_category = st.selectbox(

        "Choose a Category to Explore",

        drill_categories

    )


    # SUB-CATEGORY ANALYSIS

    drill_data = (

        filtered_df[

            filtered_df["Category"]
            == selected_drill_category

        ]

        .groupby(
            "Sub-Category",
            as_index=False
        )

        .agg(

            Sales=("Sales", "sum"),

            Profit=("Profit", "sum")

        )

        .sort_values(
            "Sales",
            ascending=False
        )

    )


    drill_fig = px.bar(

        drill_data,

        x="Sub-Category",

        y="Sales",

        color="Sub-Category",

        hover_data=[
            "Profit"
        ],

        title=(
            f"Sub-Category Analysis: "
            f"{selected_drill_category}"
        )

    )

    drill_fig = improve_chart_readability(
        drill_fig
    )

    st.plotly_chart(

        drill_fig,

        use_container_width=True

    )


# =====================================================
# 14. AUTOMATED BUSINESS INSIGHTS
# =====================================================

st.divider()

st.subheader(
    "💡 Automated Business Insights"
)


# TOP SALES CATEGORY

category_sales = (

    filtered_df

    .groupby("Category")["Sales"]

    .sum()

)

top_category = category_sales.idxmax()

top_category_sales = category_sales.max()


# BEST PROFIT REGION

region_profit = (

    filtered_df

    .groupby("Region")["Profit"]

    .sum()

)

top_region = region_profit.idxmax()

top_region_profit = region_profit.max()


# LOWEST PROFIT SUB-CATEGORY

subcategory_profit = (

    filtered_df

    .groupby("Sub-Category")["Profit"]

    .sum()

)

worst_subcategory = subcategory_profit.idxmin()

worst_profit = subcategory_profit.min()


# INSIGHT CARDS

insight1, insight2, insight3 = st.columns(3)


with insight1:

    st.info(

        f"""

        **Top Sales Category**

        ### {top_category}

        Total Sales: {top_category_sales:,.2f}

        """

    )


with insight2:

    st.info(

        f"""

        **Best Profit Region**

        ### {top_region}

        Total Profit: {top_region_profit:,.2f}

        """

    )


with insight3:

    if worst_profit < 0:

        st.warning(

            f"""

            **Loss-Making Sub-Category**

            ### {worst_subcategory}

            Total Loss: {worst_profit:,.2f}

            """

        )

    else:

        st.info(

            f"""

            **Lowest Profit Sub-Category**

            ### {worst_subcategory}

            Total Profit: {worst_profit:,.2f}

            """

        )


st.caption(

    "Business insights are automatically recalculated "
    "according to the selected filters."

)


# =====================================================
# 15. FILTERED CSV DOWNLOAD
# =====================================================

st.divider()

st.subheader(
    "📥 Download Filtered Data"
)


csv_data = (

    filtered_df

    .to_csv(index=False)

    .encode("utf-8-sig")

)


st.download_button(

    label="Download Filtered Dataset",

    data=csv_data,

    file_name="global_superstore_filtered.csv",

    mime="text/csv"

)


# OPTIONAL DATA PREVIEW

with st.expander(
    "Preview Filtered Transactions"
):

    st.dataframe(

        filtered_df.head(500),

        use_container_width=True

    )


# =====================================================
# 16. DASHBOARD FOOTER
# =====================================================

st.divider()

st.caption(

    "Global Superstore | Business Intelligence & Data Mining"

)

st.caption(

    "Developed using Python, Pandas, Streamlit and Plotly."

)
