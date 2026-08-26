import streamlit as st
import pandas as pd
import numpy as np
from pathlib import Path


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="FlipKartLens | E-Commerce Analytics",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown("""
<style>

.stApp {
    background: #070b14;
    color: #f5f7fa;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0d1526 0%, #09111f 100%);
    border-right: 1px solid #1e2d45;
}

/* Main headings */
h1 {
    font-weight: 800 !important;
}

h2 {
    font-weight: 750 !important;
}

h3 {
    font-weight: 700 !important;
}

/* Metrics */
div[data-testid="stMetric"] {
    background: linear-gradient(
        145deg,
        #111b2e,
        #0d1626
    );
    border: 1px solid #263b5c;
    border-radius: 16px;
    padding: 18px;
    box-shadow: 0 8px 25px rgba(0,0,0,0.20);
}

div[data-testid="stMetricLabel"] {
    color: #aebbd0;
}

div[data-testid="stMetricValue"] {
    color: #f7f9fc;
    font-weight: 700;
}

/* Buttons */
.stButton > button {
    border-radius: 10px;
    border: 1px solid #294a76;
    background: #101d32;
    color: #eaf2ff;
    font-weight: 600;
    transition: 0.2s;
}

.stButton > button:hover {
    border-color: #3da5ff;
    background: #142642;
}

/* Inputs */
.stTextInput > div > div > input {
    background: #101a2c;
    color: white;
    border: 1px solid #29405f;
    border-radius: 10px;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    background: #10192a;
    border: 1px solid #263b5c;
    border-radius: 14px;
}

/* Info boxes */
.info-card {
    background: linear-gradient(
        135deg,
        #10223b,
        #111a31
    );
    border: 1px solid #28476c;
    border-radius: 16px;
    padding: 22px;
    margin-bottom: 18px;
}

.info-card-title {
    color: #4db2ff;
    font-size: 19px;
    font-weight: 700;
}

.info-card-text {
    color: #c8d2e3;
    font-size: 15px;
}

/* AI banner */
.ai-banner {
    background: linear-gradient(
        135deg,
        #101f3c,
        #19143c
    );
    border: 1px solid #35558b;
    border-radius: 18px;
    padding: 24px;
    margin: 15px 0 25px 0;
}

.ai-banner-title {
    font-size: 26px;
    font-weight: 800;
    color: #f5f7ff;
}

.ai-banner-text {
    color: #aebbd0;
    margin-top: 7px;
}

/* Search box */
.search-box {
    background: #0f192a;
    border: 1px solid #2b4569;
    border-radius: 14px;
    padding: 12px;
}

/* Small badges */
.badge {
    display: inline-block;
    padding: 5px 10px;
    border-radius: 20px;
    background: #142642;
    border: 1px solid #31527b;
    color: #71bcff;
    font-size: 13px;
    margin-right: 6px;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# LOAD DATA
# ============================================================

@st.cache_data
def load_data():

    base_dir = Path(__file__).resolve().parent.parent

    possible_paths = [
        base_dir / "data" / "flipkart_cleaned.csv",
        base_dir / "flipkart_cleaned.csv",
        Path.cwd() / "data" / "flipkart_cleaned.csv",
        Path.cwd() / "flipkart_cleaned.csv",
    ]

    file_path = None

    for path in possible_paths:
        if path.exists():
            file_path = path
            break

    if file_path is None:
        st.error("❌ flipkart_cleaned.csv was not found.")
        st.stop()

    df = pd.read_csv(file_path)

    # IMPORTANT:
    # Never remove rows based on rating.
    # Dataset remains exactly as supplied.
    return df


df = load_data()


# ============================================================
# ORIGINAL DATASET COUNT
# ============================================================

ORIGINAL_TOTAL = len(df)


# ============================================================
# COLUMN DETECTION
# ============================================================

def find_column(dataframe, possible_names):

    lower_columns = {
        str(col).strip().lower(): col
        for col in dataframe.columns
    }

    # Exact match
    for name in possible_names:

        name_lower = name.strip().lower()

        if name_lower in lower_columns:
            return lower_columns[name_lower]

    # Partial match
    for col in dataframe.columns:

        col_lower = str(col).strip().lower()

        for name in possible_names:

            if name.strip().lower() in col_lower:
                return col

    return None


product_col = find_column(
    df,
    [
        "product_name",
        "product",
        "name",
        "title"
    ]
)

brand_col = find_column(
    df,
    [
        "brand",
        "brand_name"
    ]
)

category_col = find_column(
    df,
    [
        "category",
        "main_category",
        "product_category"
    ]
)

selling_price_col = find_column(
    df,
    [
        "selling_price",
        "selling price",
        "sale_price",
        "sale price",
        "discounted_price",
        "discounted price"
    ]
)

retail_price_col = find_column(
    df,
    [
        "retail_price",
        "retail price",
        "mrp",
        "original_price",
        "original price"
    ]
)

discount_col = find_column(
    df,
    [
        "discount_percentage",
        "discount_percent",
        "discount %",
        "discount"
    ]
)

rating_col = find_column(
    df,
    [
        "rating",
        "ratings",
        "product_rating"
    ]
)


# ============================================================
# CLEAN DISPLAY VALUES
# ============================================================

# Do NOT drop these rows.
# Only clean their display values.

if brand_col is not None:

    df[brand_col] = (
        df[brand_col]
        .astype("string")
        .str.strip()
    )

    invalid_brands = [
        "",
        "nan",
        "none",
        "null",
        "unknown",
        "na",
        "n/a"
    ]

    df.loc[
        df[brand_col]
        .fillna("")
        .str.lower()
        .isin(invalid_brands),
        brand_col
    ] = "Unbranded"


if category_col is not None:

    df[category_col] = (
        df[category_col]
        .astype("string")
        .str.strip()
    )

    df[category_col] = df[category_col].fillna("Uncategorized")


# ============================================================
# NUMERIC CLEANING
# ============================================================

def convert_numeric(dataframe, column):

    if column is None:

        return pd.Series(
            np.nan,
            index=dataframe.index,
            dtype="float64"
        )

    return pd.to_numeric(
        dataframe[column]
        .astype(str)
        .str.replace("₹", "", regex=False)
        .str.replace(",", "", regex=False)
        .str.replace("%", "", regex=False)
        .str.strip(),
        errors="coerce"
    )


selling_price = convert_numeric(df, selling_price_col)
retail_price = convert_numeric(df, retail_price_col)
discount = convert_numeric(df, discount_col)
rating = convert_numeric(df, rating_col)


# ============================================================
# CALCULATE DISCOUNT WHEN NECESSARY
# ============================================================

if discount_col is None:

    if (
        selling_price_col is not None
        and retail_price_col is not None
    ):

        discount = (
            (retail_price - selling_price)
            / retail_price
        ) * 100

        discount = discount.replace(
            [np.inf, -np.inf],
            np.nan
        )


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def format_currency(value):

    if pd.isna(value):
        return "N/A"

    return f"₹{value:,.0f}"


def format_percentage(value):

    if pd.isna(value):
        return "N/A"

    return f"{value:.2f}%"


def get_discount_series(dataframe):

    if discount_col is not None:

        result = convert_numeric(
            dataframe,
            discount_col
        )

    else:

        selling = convert_numeric(
            dataframe,
            selling_price_col
        )

        retail = convert_numeric(
            dataframe,
            retail_price_col
        )

        result = (
            (retail - selling)
            / retail
        ) * 100

    return result.replace(
        [np.inf, -np.inf],
        np.nan
    )


def show_metrics(dataframe):

    current_selling = convert_numeric(
        dataframe,
        selling_price_col
    )

    current_discount = get_discount_series(
        dataframe
    )

    current_rating = convert_numeric(
        dataframe,
        rating_col
    )

    total_products = len(dataframe)

    average_rating = (
        current_rating.mean()
        if current_rating.notna().any()
        else np.nan
    )

    average_discount = (
        current_discount.mean()
        if current_discount.notna().any()
        else np.nan
    )

    median_price = (
        current_selling.median()
        if current_selling.notna().any()
        else np.nan
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Total Products",
            f"{total_products:,}"
        )

    with col2:
        st.metric(
            "Average Rating",
            "N/A"
            if pd.isna(average_rating)
            else f"{average_rating:.2f}"
        )

    with col3:
        st.metric(
            "Average Discount",
            format_percentage(
                average_discount
            )
        )

    with col4:
        st.metric(
            "Median Price",
            format_currency(
                median_price
            )
        )


# ============================================================
# SIDEBAR
# ============================================================

st.sidebar.markdown(
    """
    # 🛍️ FlipKartLens

    **E-Commerce Data Analytics & Business Intelligence**

    Interactive analytics powered by **Python + Pandas + Streamlit**
    """
)

st.sidebar.divider()


# ============================================================
# NAVIGATION
# ============================================================

page = st.sidebar.radio(
    "🧭 Navigate",
    [
        "🏠 Overview",
        "📊 Dashboard",
        "💡 Insights",
        "🤖 AI Analyst",
        "🔎 Product Explorer",
        "📁 Dataset"
    ]
)


# ============================================================
# FILTERS
# ============================================================

st.sidebar.divider()

st.sidebar.markdown("## 🎯 Filters")


# Category filter
if category_col is not None:

    categories = sorted(
        df[category_col]
        .dropna()
        .astype(str)
        .unique()
        .tolist()
    )

    selected_categories = st.sidebar.multiselect(
        "📦 Category",
        categories
    )

else:

    selected_categories = []


# Brand filter
if brand_col is not None:

    brands = sorted(
        df[brand_col]
        .dropna()
        .astype(str)
        .unique()
        .tolist()
    )

    selected_brands = st.sidebar.multiselect(
        "🏷️ Brand",
        brands
    )

else:

    selected_brands = []


# ============================================================
# FILTER DATA
# ============================================================

filtered_df = df.copy()


if (
    selected_categories
    and category_col is not None
):

    filtered_df = filtered_df[
        filtered_df[category_col]
        .astype(str)
        .isin(selected_categories)
    ]


if (
    selected_brands
    and brand_col is not None
):

    filtered_df = filtered_df[
        filtered_df[brand_col]
        .astype(str)
        .isin(selected_brands)
    ]


# ============================================================
# PRICE FILTER
# ============================================================

if selling_price.notna().any():

    min_price = float(
        selling_price.dropna().min()
    )

    max_price = float(
        selling_price.dropna().max()
    )

    if min_price < max_price:

        selected_price = st.sidebar.slider(
            "💰 Selling Price",
            min_value=min_price,
            max_value=max_price,
            value=(min_price, max_price)
        )

        filtered_prices = convert_numeric(
            filtered_df,
            selling_price_col
        )

        filtered_df = filtered_df[
            filtered_prices.between(
                selected_price[0],
                selected_price[1]
            )
        ]


# ============================================================
# DISCOUNT FILTER
# ============================================================

discount_values = get_discount_series(df)

if discount_values.notna().any():

    discount_min = float(
        discount_values.dropna().min()
    )

    discount_max = float(
        discount_values.dropna().max()
    )

    if discount_min < discount_max:

        selected_discount = st.sidebar.slider(
            "🔥 Discount %",
            min_value=float(discount_min),
            max_value=float(discount_max),
            value=(
                float(discount_min),
                float(discount_max)
            )
        )

        filtered_discount = get_discount_series(
            filtered_df
        )

        filtered_df = filtered_df[
            filtered_discount.between(
                selected_discount[0],
                selected_discount[1]
            )
        ]


# ============================================================
# SIDEBAR STATUS
# ============================================================

st.sidebar.divider()

st.sidebar.markdown(
    f"""
    **Showing:** `{len(filtered_df):,}` products

    **Dataset:** `{ORIGINAL_TOTAL:,}` products
    """
)

st.sidebar.divider()

st.sidebar.caption(
    "FlipKartLens • E-Commerce Analytics"
)


# ============================================================
# OVERVIEW
# ============================================================

if page == "🏠 Overview":

    st.title("🛍️ FlipKartLens")

    st.subheader(
        "E-Commerce Data Analytics & Business Intelligence Platform"
    )

    st.write(
        "Interactive analysis of the Flipkart product catalogue "
        "to understand pricing, discounts, categories and brands."
    )

    st.divider()

    show_metrics(filtered_df)

    st.divider()

    st.header("📌 Project Objective")

    st.write(
        "FlipKartLens analyzes an e-commerce product catalogue "
        "to identify pricing patterns, discount strategies, "
        "category concentration and brand performance."
    )

    st.divider()

    st.header("📋 Dataset Summary")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.info(
            f"🛍️ **Products:** {ORIGINAL_TOTAL:,}"
        )

    with c2:
        st.info(
            f"📊 **Columns:** {len(df.columns)}"
        )

    with c3:
        st.info(
            f"🔎 **Filtered Products:** {len(filtered_df):,}"
        )

    st.divider()

    st.header("🛠️ Technology Stack")

    st.write(
        "Python • Pandas • NumPy • Streamlit • SQL • "
        "Data Visualization • Data Analytics"
    )

    st.divider()

    st.header("✨ Key Features")

    f1, f2, f3 = st.columns(3)

    with f1:
        st.markdown(
            """
            **📊 Interactive Dashboard**

            Explore categories, brands, prices and discounts.
            """
        )

    with f2:
        st.markdown(
            """
            **🤖 AI Analyst**

            Ask natural-language questions about the dataset.
            """
        )

    with f3:
        st.markdown(
            """
            **🔎 Product Explorer**

            Search and filter products instantly.
            """
        )


# ============================================================
# DASHBOARD
# ============================================================

elif page == "📊 Dashboard":

    st.title("📊 Analytics Dashboard")

    st.write(
        "Interactive overview of the selected Flipkart products."
    )

    st.divider()

    show_metrics(filtered_df)

    st.divider()

    if category_col is not None:

        st.subheader("📦 Products by Category")

        category_counts = (
            filtered_df[category_col]
            .astype(str)
            .value_counts()
            .head(15)
        )

        if not category_counts.empty:
            st.bar_chart(category_counts)

    st.divider()

    if brand_col is not None:

        st.subheader("🏷️ Top Brands")

        brand_counts = (
            filtered_df[brand_col]
            .astype(str)
            .value_counts()
        )

        # Do not let Unbranded dominate the business insight.
        brand_counts = brand_counts[
            brand_counts.index != "Unbranded"
        ].head(15)

        if not brand_counts.empty:
            st.bar_chart(brand_counts)

    st.divider()

    if selling_price_col is not None:

        st.subheader("💰 Selling Price Distribution")

        prices = convert_numeric(
            filtered_df,
            selling_price_col
        ).dropna()

        if not prices.empty:

            price_bins = pd.cut(
                prices,
                bins=15
            ).value_counts().sort_index()

            price_bins.index = price_bins.index.astype(str)

            st.bar_chart(price_bins)


# ============================================================
# INSIGHTS
# ============================================================

elif page == "💡 Insights":

    st.title("💡 Business Insights")

    st.write(
        "Key business insights derived from the product catalogue."
    )

    st.divider()

    # --------------------------------------------------------
    # PRICE
    # --------------------------------------------------------

    if selling_price_col is not None:

        prices = convert_numeric(
            filtered_df,
            selling_price_col
        ).dropna()

        if not prices.empty:

            st.subheader("💰 Pricing Insights")

            c1, c2, c3 = st.columns(3)

            with c1:
                st.metric(
                    "Minimum Price",
                    format_currency(prices.min())
                )

            with c2:
                st.metric(
                    "Maximum Price",
                    format_currency(prices.max())
                )

            with c3:
                st.metric(
                    "Median Price",
                    format_currency(prices.median())
                )

    st.divider()

    # --------------------------------------------------------
    # DISCOUNT
    # --------------------------------------------------------

    st.subheader("🏷️ Discount Insights")

    current_discount = get_discount_series(
        filtered_df
    ).dropna()

    if not current_discount.empty:

        c1, c2, c3 = st.columns(3)

        with c1:
            st.metric(
                "Average Discount",
                format_percentage(
                    current_discount.mean()
                )
            )

        with c2:
            st.metric(
                "Highest Discount",
                format_percentage(
                    current_discount.max()
                )
            )

        with c3:
            st.metric(
                "Median Discount",
                format_percentage(
                    current_discount.median()
                )
            )

    st.divider()

    # --------------------------------------------------------
    # CATEGORY
    # --------------------------------------------------------

    if category_col is not None:

        st.subheader("📦 Category Insights")

        category_counts = (
            filtered_df[category_col]
            .astype(str)
            .value_counts()
        )

        if not category_counts.empty:

            top_category = category_counts.index[0]
            top_count = category_counts.iloc[0]

            st.success(
                f"📦 **{top_category}** is the largest category "
                f"with **{top_count:,} products**."
            )

            st.bar_chart(
                category_counts.head(10)
            )

    st.divider()

    # --------------------------------------------------------
    # BRAND
    # --------------------------------------------------------

    if brand_col is not None:

        st.subheader("🏷️ Brand Insights")

        brand_counts = (
            filtered_df[brand_col]
            .astype(str)
            .value_counts()
        )

        # Remove placeholder brand from business insight.
        real_brands = brand_counts[
            brand_counts.index != "Unbranded"
        ]

        if not real_brands.empty:

            top_brand = real_brands.index[0]
            top_brand_count = real_brands.iloc[0]

            st.success(
                f"🏷️ **{top_brand}** has the largest product presence "
                f"with **{top_brand_count:,} products**."
            )

            st.bar_chart(
                real_brands.head(10)
            )


# ============================================================
# AI ANALYST
# ============================================================

elif page == "🤖 AI Analyst":

    st.title("🤖 FlipKartLens AI Analyst")

    st.write(
        "Ask questions about your Flipkart catalogue and get "
        "instant data-driven answers."
    )

    st.markdown(
        """
        <div class="ai-banner">
            <div class="ai-banner-title">
                🧠 Dataset Intelligence
            </div>
            <div class="ai-banner-text">
                Currently analyzing your selected product dataset.
                Ask about products, categories, brands, prices or discounts.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.caption(
        f"📊 Currently analyzing {len(filtered_df):,} products "
        "from the selected dataset."
    )

    st.divider()

    # ========================================================
    # QUICK ANALYSIS
    # ========================================================

    st.subheader("⚡ Quick Analysis")

    q1, q2, q3 = st.columns(3)

    with q1:

        if st.button(
            "📦 Top Category",
            use_container_width=True
        ):

            if category_col:

                counts = (
                    filtered_df[category_col]
                    .astype(str)
                    .value_counts()
                )

                if not counts.empty:

                    st.session_state[
                        "pending_question"
                    ] = "Which category has the most products?"

    with q2:

        if st.button(
            "🏷️ Top Brand",
            use_container_width=True
        ):

            st.session_state[
                "pending_question"
            ] = "Which brand has the most products?"

    with q3:

        if st.button(
            "💰 Average Price",
            use_container_width=True
        ):

            st.session_state[
                "pending_question"
            ] = "What is the average selling price?"

    q4, q5, q6 = st.columns(3)

    with q4:

        if st.button(
            "🔥 Best Discounts",
            use_container_width=True
        ):

            st.session_state[
                "pending_question"
            ] = "Which products have the highest discounts?"

    with q5:

        if st.button(
            "⭐ Rating Analysis",
            use_container_width=True
        ):

            st.session_state[
                "pending_question"
            ] = "What is the average rating?"

    with q6:

        if st.button(
            "📊 Dataset Summary",
            use_container_width=True
        ):

            st.session_state[
                "pending_question"
            ] = "Give me a summary of the dataset."

    st.divider()

    # ========================================================
    # CHATBOT LOGIC
    # ========================================================

    def answer_question(question, data):

        q = question.lower().strip()

        prices = convert_numeric(
            data,
            selling_price_col
        ).dropna()

        discounts = get_discount_series(
            data
        ).dropna()

        ratings = convert_numeric(
            data,
            rating_col
        ).dropna()

        # ----------------------------------------------------
        # GREETING
        # ----------------------------------------------------

        if q in [
            "hi",
            "hello",
            "hey",
            "hii",
            "helo"
        ]:

            return (
                "👋 Hello! I'm the FlipKartLens AI Analyst. "
                "Ask me about categories, brands, prices, "
                "discounts, ratings or products."
            )

        # ----------------------------------------------------
        # TOTAL PRODUCTS
        # ----------------------------------------------------

        if (
            "how many products" in q
            or "total products" in q
            or "number of products" in q
            or "product count" in q
        ):

            return (
                f"🛍️ The dataset contains **{len(data):,} products** "
                "in the current selection."
            )

        # ----------------------------------------------------
        # CATEGORY
        # ----------------------------------------------------

        if category_col is not None:

            category_counts = (
                data[category_col]
                .astype(str)
                .value_counts()
            )

            if (
                "category" in q
                and (
                    "most" in q
                    or "highest" in q
                    or "top" in q
                    or "largest" in q
                )
            ):

                if not category_counts.empty:

                    top = category_counts.index[0]
                    count = category_counts.iloc[0]

                    return (
                        f"📦 **{top}** has the most products "
                        f"with **{count:,} products**."
                    )

        # ----------------------------------------------------
        # BRAND
        # ----------------------------------------------------

        if brand_col is not None:

            brand_counts = (
                data[brand_col]
                .astype(str)
                .value_counts()
            )

            real_brands = brand_counts[
                brand_counts.index != "Unbranded"
            ]

            if (
                "brand" in q
                and (
                    "most" in q
                    or "highest" in q
                    or "top" in q
                    or "largest" in q
                )
            ):

                if not real_brands.empty:

                    top = real_brands.index[0]
                    count = real_brands.iloc[0]

                    return (
                        f"🏷️ **{top}** has the largest product "
                        f"presence with **{count:,} products**."
                    )

        # ----------------------------------------------------
        # AVERAGE PRICE
        # ----------------------------------------------------

        if (
            "average price" in q
            or "avg price" in q
            or "mean price" in q
            or "average selling price" in q
        ):

            if not prices.empty:

                return (
                    f"💰 The average selling price is "
                    f"**{format_currency(prices.mean())}**."
                )

            return "I couldn't find usable selling price data."

        # ----------------------------------------------------
        # MEDIAN PRICE
        # ----------------------------------------------------

        if (
            "median price" in q
            or "middle price" in q
        ):

            if not prices.empty:

                return (
                    f"💰 The median selling price is "
                    f"**{format_currency(prices.median())}**."
                )

        # ----------------------------------------------------
        # MINIMUM PRICE
        # ----------------------------------------------------

        if (
            "minimum price" in q
            or "lowest price" in q
            or "cheapest" in q
        ):

            if not prices.empty:

                return (
                    f"💸 The minimum selling price is "
                    f"**{format_currency(prices.min())}**."
                )

        # ----------------------------------------------------
        # MAXIMUM PRICE
        # ----------------------------------------------------

        if (
            "maximum price" in q
            or "highest price" in q
            or "most expensive" in q
        ):

            if not prices.empty:

                return (
                    f"💎 The maximum selling price is "
                    f"**{format_currency(prices.max())}**."
                )

        # ----------------------------------------------------
        # DISCOUNT
        # ----------------------------------------------------

        if (
            "discount" in q
            and (
                "average" in q
                or "avg" in q
                or "mean" in q
            )
        ):

            if not discounts.empty:

                return (
                    f"🔥 The average discount is "
                    f"**{format_percentage(discounts.mean())}**."
                )

        if (
            "highest discount" in q
            or "best discount" in q
            or "maximum discount" in q
        ):

            if not discounts.empty:

                max_discount = discounts.max()

                return (
                    f"🔥 The highest discount in the dataset is "
                    f"**{format_percentage(max_discount)}**."
                )

        # ----------------------------------------------------
        # RATING
        # ----------------------------------------------------

        if (
            "rating" in q
            or "ratings" in q
        ):

            if not ratings.empty:

                return (
                    f"⭐ The average rating is "
                    f"**{ratings.mean():.2f}**."
                )

            return (
                "⭐ Rating data is not available for enough "
                "products to calculate this metric."
            )

        # ----------------------------------------------------
        # DATASET SUMMARY
        # ----------------------------------------------------

        if (
            "summary" in q
            or "dataset" in q
            or "overview" in q
        ):

            response = (
                f"📊 **FlipKartLens Dataset Summary**\n\n"
                f"- Products: **{len(data):,}**\n"
                f"- Columns: **{len(data.columns)}**\n"
            )

            if not prices.empty:
                response += (
                    f"- Average Price: "
                    f"**{format_currency(prices.mean())}**\n"
                )

            if not discounts.empty:
                response += (
                    f"- Average Discount: "
                    f"**{format_percentage(discounts.mean())}**\n"
                )

            if not ratings.empty:
                response += (
                    f"- Average Rating: "
                    f"**{ratings.mean():.2f}**"
                )

            return response

        # ----------------------------------------------------
        # PRODUCT SEARCH
        # ----------------------------------------------------

        if product_col is not None:

            product_text = (
                data[product_col]
                .astype(str)
            )

            search_terms = q.split()

            matches = data[
                product_text.str.lower().str.contains(
                    q,
                    regex=False,
                    na=False
                )
            ]

            if not matches.empty:

                names = (
                    matches[product_col]
                    .astype(str)
                    .head(5)
                    .tolist()
                )

                result = (
                    f"🔎 I found **{len(matches):,} matching "
                    "products**. Here are some examples:\n\n"
                )

                for name in names:
                    result += f"- {name}\n"

                return result

        # ----------------------------------------------------
        # FALLBACK
        # ----------------------------------------------------

        return (
            "🤔 I can answer questions such as:\n\n"
            "- Which category has the most products?\n"
            "- Which brand has the most products?\n"
            "- What is the average selling price?\n"
            "- What is the median price?\n"
            "- What is the highest discount?\n"
            "- What is the average rating?\n"
            "- How many products are there?\n"
            "- Give me a dataset summary.\n"
            "- Search for a specific product."
        )


    # ========================================================
    # CHAT HISTORY
    # ========================================================

    if "chat_history" not in st.session_state:

        st.session_state.chat_history = []


    # Show previous messages

    for message in st.session_state.chat_history:

        with st.chat_message(
            message["role"]
        ):

            st.markdown(
                message["content"]
            )


    # ========================================================
    # PENDING QUICK QUESTION
    # ========================================================

    pending_question = st.session_state.pop(
        "pending_question",
        None
    )


    # ========================================================
    # CHAT INPUT
    # ========================================================

    user_question = st.chat_input(
        "Ask FlipKartLens something about the dataset..."
    )


    question_to_answer = (
        user_question
        if user_question
        else pending_question
    )


    if question_to_answer:

        # User message

        st.session_state.chat_history.append(
            {
                "role": "user",
                "content": question_to_answer
            }
        )

        with st.chat_message("user"):
            st.markdown(question_to_answer)

        # AI answer

        answer = answer_question(
            question_to_answer,
            filtered_df
        )

        st.session_state.chat_history.append(
            {
                "role": "assistant",
                "content": answer
            }
        )

        with st.chat_message("assistant"):
            st.markdown(answer)


    # ========================================================
    # SUGGESTIONS
    # ========================================================

    st.divider()

    st.subheader("💬 Try asking")

    suggestions = [
        "Which category has the most products?",
        "Which brand has the most products?",
        "What is the average selling price?",
        "What is the highest discount?",
        "What is the average rating?",
        "Give me a summary of the dataset."
    ]

    for suggestion in suggestions:

        st.markdown(
            f"• `{suggestion}`"
        )


# ============================================================
# PRODUCT EXPLORER
# ============================================================

elif page == "🔎 Product Explorer":

    st.title("🔎 Product Explorer")

    st.write(
        f"Explore and search through **{len(filtered_df):,}** "
        f"products from the **{ORIGINAL_TOTAL:,}** product dataset."
    )

    st.divider()

    # ========================================================
    # SEARCH
    # ========================================================

    st.subheader("🔍 Search Products")

    search_query = st.text_input(
        "Search by product name, brand or category",
        placeholder="Example: laptop, samsung, shoes, mobile...",
        label_visibility="collapsed"
    )

    explorer_df = filtered_df.copy()

    if search_query.strip():

        query = search_query.strip().lower()

        search_columns = []

        for col in [
            product_col,
            brand_col,
            category_col
        ]:

            if col is not None and col in explorer_df.columns:
                search_columns.append(col)

        if search_columns:

            mask = pd.Series(
                False,
                index=explorer_df.index
            )

            for col in search_columns:

                mask = (
                    mask
                    | explorer_df[col]
                    .astype(str)
                    .str.lower()
                    .str.contains(
                        query,
                        regex=False,
                        na=False
                    )
                )

            explorer_df = explorer_df[mask]

    # Search status

    if search_query.strip():

        st.info(
            f"🔎 Found **{len(explorer_df):,} products** "
            f"matching **{search_query}**."
        )

    else:

        st.caption(
            f"Showing {len(explorer_df):,} products."
        )

    st.divider()

    # ========================================================
    # DISPLAY COLUMNS
    # ========================================================

    display_columns = []

    for column in [
        product_col,
        brand_col,
        category_col,
        retail_price_col,
        selling_price_col,
        discount_col,
        rating_col
    ]:

        if (
            column is not None
            and column in explorer_df.columns
            and column not in display_columns
        ):

            display_columns.append(column)

    display_df = explorer_df[
        display_columns
    ].copy()

    # ========================================================
    # ADD CALCULATED DISCOUNT IF NEEDED
    # ========================================================

    if (
        discount_col is None
        and not display_df.empty
    ):

        display_df["Discount %"] = (
            get_discount_series(
                explorer_df
            ).values
        )


    # ========================================================
    # RENAME
    # ========================================================

    rename_map = {}

    if product_col is not None:
        rename_map[product_col] = "Product Name"

    if brand_col is not None:
        rename_map[brand_col] = "Brand"

    if category_col is not None:
        rename_map[category_col] = "Category"

    if retail_price_col is not None:
        rename_map[retail_price_col] = "Retail Price"

    if selling_price_col is not None:
        rename_map[selling_price_col] = "Selling Price"

    if discount_col is not None:
        rename_map[discount_col] = "Discount %"

    if rating_col is not None:
        rename_map[rating_col] = "Rating"

    display_df = display_df.rename(
        columns=rename_map
    )

    # ========================================================
    # SHOW TABLE
    # ========================================================

    st.dataframe(
        display_df,
        use_container_width=True,
        height=600,
        hide_index=True
    )


# ============================================================
# DATASET PAGE
# ============================================================

elif page == "📁 Dataset":

    st.title("📁 Dataset")

    st.write(
        "Source: **flipkart_cleaned.csv**"
    )

    st.divider()

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric(
            "Total Products",
            f"{ORIGINAL_TOTAL:,}"
        )

    with c2:
        st.metric(
            "Columns",
            len(df.columns)
        )

    with c3:
        st.metric(
            "Filtered Products",
            f"{len(filtered_df):,}"
        )

    st.divider()

    st.subheader("📋 Dataset Preview")

    st.dataframe(
        df.head(100),
        use_container_width=True,
        height=600,
        hide_index=True
    )

    st.divider()

    st.subheader("📊 Dataset Information")

    info_df = pd.DataFrame({
        "Column": df.columns,
        "Data Type": [
            str(dtype)
            for dtype in df.dtypes
        ],
        "Missing Values": [
            int(df[col].isna().sum())
            for col in df.columns
        ],
        "Unique Values": [
            int(df[col].nunique())
            for col in df.columns
        ]
    })

    st.dataframe(
        info_df,
        use_container_width=True,
        hide_index=True
    )


# ============================================================
# END
# ============================================================
