
import streamlit as st
import json
import os

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Bengaluru Home Price Predictor",
    page_icon="🏡",
    layout="wide"
)

# --------------------------------------------------
# LOAD TRAINED MODEL PARAMETERS
# --------------------------------------------------

MODEL_PATH = os.path.join("model", "model_parameters.json")

with open(MODEL_PATH, "r") as f:
    model_data = json.load(f)

intercept = model_data["intercept"]
coefficients = model_data["coefficients"]
columns = model_data["columns"]

# --------------------------------------------------
# CUSTOM CSS - DARK NAVY + WHITE + TEAL THEME
# --------------------------------------------------

st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #0B1220;
    color: #F1F5F9;
}

/* Header */
[data-testid="stHeader"] {
    background-color: #0B1220;
}

/* Main title */
.main-title {
    font-size: 38px;
    font-weight: 800;
    color: #F8FAFC;
}

.subtitle {
    color: #94A3B8;
    font-size: 17px;
}

/* General text */
h1, h2, h3, h4, p, label {
    color: #E2E8F0;
}

/* Dropdowns - WHITE */
div[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    border: 1px solid #CBD5E1 !important;
}

div[data-testid="stSelectbox"] div[data-baseweb="select"] span {
    color: #17324D !important;
}

div[data-testid="stSelectbox"] div[data-baseweb="select"] svg {
    fill: #17324D !important;
}

/* Dropdown options */
div[data-baseweb="popover"] {
    background-color: #FFFFFF !important;
}

div[data-baseweb="popover"] li {
    background-color: #FFFFFF !important;
    color: #17324D !important;
}

div[data-baseweb="popover"] li:hover {
    background-color: #E2E8F0 !important;
}

/* Total Area - WHITE */
div[data-testid="stNumberInput"] input {
    background-color: #FFFFFF !important;
    color: #17324D !important;
    border: 1px solid #CBD5E1 !important;
}

/* Number input buttons */
div[data-testid="stNumberInput"] button {
    background-color: #FFFFFF !important;
    color: #17324D !important;
}

/* Prediction and performance metric cards */
div[data-testid="stMetric"] {
    background: #172337;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #26364D;
}

div[data-testid="stMetric"] label {
    color: #CBD5E1 !important;
}

div[data-testid="stMetricValue"] {
    color: #2DD4BF !important;
}

/* Predict button */
.stButton > button {
    background-color: #0D9488;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 24px;
    font-weight: 600;
}

.stButton > button:hover {
    background-color: #0F766E;
    color: white;
    border: none;
}

/* Property summary card */
.property-summary {
    background-color: #FFFFFF;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #DBE4EE;
    color: #17324D;
}

.property-summary h4,
.property-summary p {
    color: #17324D !important;
}

/* Dividers */
hr {
    border-color: #334155;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    '<div class="main-title">🏡 Bengaluru Home Price Predictor</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Smart property price estimation powered by Machine Learning</div>',
    unsafe_allow_html=True
)

st.divider()

# --------------------------------------------------
# PROPERTY INPUT SECTION
# --------------------------------------------------

st.subheader("🏠 Enter Property Details")

st.write(
    "Provide the details below to estimate your property's market price."
)

col1, col2 = st.columns(2)

with col1:

    locations = columns[3:]

    selected_location = st.selectbox(
        "📍 Select Location",
        locations,
        format_func=lambda x: x.title()
    )

    sqft = st.number_input(
        "📐 Total Area (Square Feet)",
        min_value=300,
        max_value=10000,
        value=1000,
        step=50
    )

with col2:

    bhk = st.selectbox(
        "🛏️ Number of Bedrooms (BHK)",
        [1, 2, 3, 4, 5]
    )

    bath = st.selectbox(
        "🚿 Number of Bathrooms",
        [1, 2, 3, 4, 5]
    )

st.divider()

# --------------------------------------------------
# HOUSE PRICE PREDICTION
# --------------------------------------------------

if st.button("🔍 Predict House Price", use_container_width=True):

    input_data = [0.0] * len(columns)

    input_data[0] = float(sqft)
    input_data[1] = float(bath)
    input_data[2] = float(bhk)

    if selected_location in columns:
        input_data[columns.index(selected_location)] = 1.0

    predicted_price = intercept + sum(
        c * x for c, x in zip(coefficients, input_data)
    )

    # Property category
    if predicted_price < 50:
        category = "Budget Property 🟢"

    elif predicted_price < 100:
        category = "Premium Property 🟡"

    else:
        category = "Luxury Property 🔵"

    # Prediction result
    st.markdown("### 📊 Prediction Result")

    result_col1, result_col2, result_col3 = st.columns(3)

    with result_col1:
        st.metric(
            "Estimated Property Price",
            f"₹ {predicted_price:.2f} Lakhs"
        )

    with result_col2:
        st.metric(
            "Property Area",
            f"{sqft} sqft"
        )

    with result_col3:
        st.metric(
            "Configuration",
            f"{bhk} BHK"
        )

    st.success(
        "Your house price prediction has been generated successfully!"
    )

    st.info(f"Property Category: {category}")

    # Property summary
    st.markdown("### 🏡 Property Summary")

    st.markdown(
        f"""
        <div class="property-summary">
            <h4>Selected Property Details</h4>
            <p>📍 <b>Location:</b> {selected_location.title()}</p>
            <p>📐 <b>Area:</b> {sqft} Square Feet</p>
            <p>🛏️ <b>Bedrooms:</b> {bhk} BHK</p>
            <p>🚿 <b>Bathrooms:</b> {bath}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.caption(
        "Note: This is an estimated price based on a trained "
        "Linear Regression model. Actual market prices may vary."
    )

# --------------------------------------------------
# MODEL PERFORMANCE
# --------------------------------------------------

st.markdown("## 📈 Model Performance")

metric1, metric2, metric3 = st.columns(3)

with metric1:
    st.metric("R² Score", "86.29%")

with metric2:
    st.metric("MAE", "₹16.16 Lakhs")

with metric3:
    st.metric("RMSE", "₹26.67 Lakhs")

st.caption(
    "Model evaluation results obtained during training and testing."
)

# --------------------------------------------------
# ABOUT PROJECT
# --------------------------------------------------

st.divider()

st.markdown("## 📘 About This Project")

about_col1, about_col2 = st.columns(2)

with about_col1:

    st.markdown("""
    **Bengaluru House Price Prediction**

    This project estimates residential property prices
    in Bengaluru using a Machine Learning model.

    It uses property details such as:

    - Location
    - Total square feet
    - Number of bedrooms
    - Number of bathrooms
    """)

with about_col2:

    st.markdown("""
    **Technology Stack**

    - Python
    - Pandas & NumPy
    - Scikit-learn
    - Linear Regression
    - Streamlit
    """)

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.markdown(
    "<center>Built with ❤️ using Python, Streamlit & Machine Learning</center>",
    unsafe_allow_html=True
)
