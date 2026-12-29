
import streamlit as st
import json
import os
import pandas as pd

# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Bengaluru Home Price Predictor",
    page_icon="🏡",
    layout="wide"
)

# ==================================================
# LOAD MODEL
# ==================================================

MODEL_PATH = os.path.join("model", "model_parameters.json")

if not os.path.exists(MODEL_PATH):
    st.error("Model file not found: model/model_parameters.json")
    st.stop()

with open(MODEL_PATH, "r") as f:
    model_data = json.load(f)

intercept = model_data["intercept"]
coefficients = model_data["coefficients"]
columns = model_data["columns"]

# ==================================================
# LIGHT THEME CSS
# ==================================================

st.markdown("""
<style>

.stApp {
    background-color: #F4F7FB;
    color: #172B4D;
}

[data-testid="stHeader"] {
    background-color: #F4F7FB;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

/* Text */
h1, h2, h3, h4, p, label {
    color: #172B4D;
}

.hero {
    background: linear-gradient(115deg, #102A43, #176B87);
    padding: 38px;
    border-radius: 20px;
    margin-bottom: 28px;
}

.hero h1 {
    color: #FFFFFF !important;
    font-size: 38px;
    font-weight: 800;
    margin-bottom: 10px;
}

.hero p {
    color: #D9EAF2 !important;
    font-size: 17px;
}

.hero-tag {
    display: inline-block;
    background: #D5F5EF;
    color: #087E72;
    padding: 7px 13px;
    border-radius: 20px;
    font-size: 13px;
    font-weight: 700;
    margin-bottom: 15px;
}

/* Section heading */
.section-title {
    font-size: 25px;
    font-weight: 800;
    color: #102A43;
    margin: 25px 0 8px 0;
}

.section-subtitle {
    color: #64748B;
    font-size: 15px;
    margin-bottom: 18px;
}

/* Input fields */
div[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
    background: #FFFFFF !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 9px !important;
}

div[data-testid="stSelectbox"] span {
    color: #17324D !important;
}

div[data-testid="stNumberInput"] input {
    background: #FFFFFF !important;
    color: #17324D !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 9px !important;
}

div[data-testid="stNumberInput"] button {
    background: #FFFFFF !important;
    color: #17324D !important;
}

div[data-testid="stWidgetLabel"] p {
    color: #243B53 !important;
    font-weight: 600;
}

/* Input and result cards */
div[data-testid="stVerticalBlockBorderWrapper"] {
    border-color: #DCE5EF !important;
    border-radius: 16px !important;
    background: #FFFFFF;
}

/* Buttons */
.stButton > button {
    background: #0D9488;
    color: white !important;
    border: none;
    border-radius: 10px;
    min-height: 48px;
    font-weight: 700;
    transition: 0.2s;
}

.stButton > button:hover {
    background: #0F766E;
    color: white !important;
}

/* Metrics */
div[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #DCE5EF;
    border-radius: 15px;
    padding: 20px;
    box-shadow: 0 3px 12px rgba(16, 42, 67, 0.05);
}

div[data-testid="stMetricLabel"] {
    color: #64748B !important;
}

div[data-testid="stMetricValue"] {
    color: #087E72 !important;
    font-weight: 800;
}

/* Prediction highlight */
.prediction-card {
    background: linear-gradient(115deg, #0D9488, #0F766E);
    padding: 27px;
    border-radius: 16px;
    color: white;
    margin: 15px 0;
}

.prediction-card p {
    color: #D9FFFA !important;
    margin: 0;
    font-size: 15px;
}

.prediction-card h1 {
    color: white !important;
    font-size: 38px;
    margin: 8px 0;
}

/* Summary */
.summary-card {
    background: #FFFFFF;
    border: 1px solid #DCE5EF;
    border-radius: 15px;
    padding: 22px;
}

.summary-card p {
    color: #334E68 !important;
    font-size: 16px;
    margin: 12px 0;
}

/* Information banner */
.info-card {
    background: #E8F5F8;
    border-left: 5px solid #176B87;
    padding: 16px;
    border-radius: 9px;
    color: #17324D;
    margin: 15px 0;
}

/* Dataframe */
div[data-testid="stDataFrame"] {
    border: 1px solid #DCE5EF;
    border-radius: 12px;
}

/* Footer */
.footer {
    text-align: center;
    color: #64748B;
    padding: 25px;
    font-size: 14px;
}

hr {
    border-color: #DCE5EF;
}

</style>
""", unsafe_allow_html=True)

# ==================================================
# HERO SECTION
# ==================================================

st.markdown("""
<div class="hero">
    <div class="hero-tag">MACHINE LEARNING PROJECT</div>
    <h1>🏡 Bengaluru Home Price Predictor</h1>
    <p>
        Discover estimated property prices in Bengaluru
        using machine learning and property analytics.
    </p>
</div>
""", unsafe_allow_html=True)

# ==================================================
# PROPERTY INPUT
# ==================================================

st.markdown(
    '<div class="section-title">🏠 Property Information</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">'
    'Enter your property details to generate an estimated price.'
    '</div>',
    unsafe_allow_html=True
)

with st.container(border=True):

    col1, col2 = st.columns(2)

    with col1:

        locations = columns[3:]

        selected_location = st.selectbox(
            "📍 Property Location",
            locations,
            format_func=lambda x: x.title()
        )

        sqft = st.number_input(
            "📐 Total Area (sqft)",
            min_value=300,
            max_value=10000,
            value=1000,
            step=50
        )

    with col2:

        bhk = st.selectbox(
            "🛏️ Number of Bedrooms",
            [1, 2, 3, 4, 5]
        )

        bath = st.selectbox(
            "🚿 Number of Bathrooms",
            [1, 2, 3, 4, 5]
        )

    predict = st.button(
        "🔍  Estimate Property Price",
        use_container_width=True
    )

# ==================================================
# PREDICTION
# ==================================================

if predict:

    input_data = [0.0] * len(columns)

    input_data[0] = float(sqft)
    input_data[1] = float(bath)
    input_data[2] = float(bhk)

    if selected_location in columns:
        input_data[columns.index(selected_location)] = 1.0

    predicted_price = intercept + sum(
        c * x for c, x in zip(coefficients, input_data)
    )

    if not pd.notna(predicted_price) or predicted_price < 0:
        st.error("Unable to generate a valid prediction.")
    else:
        st.session_state["prediction_result"] = {
            "price": predicted_price,
            "location": selected_location,
            "sqft": sqft,
            "bhk": bhk,
            "bath": bath
        }

# ==================================================
# PREDICTION RESULT
# ==================================================

if "prediction_result" in st.session_state:

    result = st.session_state["prediction_result"]

    st.markdown(
        '<div class="section-title">📊 Prediction Results</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        f"""
        <div class="prediction-card">
            <p>YOUR ESTIMATED PROPERTY PRICE</p>
            <h1>₹ {result["price"]:.2f} Lakhs</h1>
            <p>Estimated using the deployed Linear Regression model</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    r1, r2, r3 = st.columns(3)

    with r1:
        st.metric("📐 Property Area", f'{result["sqft"]} sqft')

    with r2:
        st.metric("🛏️ Configuration", f'{result["bhk"]} BHK')

    with r3:
        st.metric("🚿 Bathrooms", str(result["bath"]))

    st.markdown("#### 🏡 Property Summary")

    st.markdown(
        f"""
        <div class="summary-card">
            <p>📍 <b>Location:</b> {result["location"].title()}</p>
            <p>📐 <b>Area:</b> {result["sqft"]} square feet</p>
            <p>🛏️ <b>Bedrooms:</b> {result["bhk"]} BHK</p>
            <p>🚿 <b>Bathrooms:</b> {result["bath"]}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.info(
        "This is an estimated price, not a guaranteed market value. "
        "Actual property prices may vary."
    )

# ==================================================
# MODEL COMPARISON
# ==================================================

st.divider()

st.markdown(
    '<div class="section-title">📈 Machine Learning Model Comparison</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">'
    'Results from our Colab model-comparison experiment '
    'using the same train-test split.'
    '</div>',
    unsafe_allow_html=True
)

comparison_data = pd.DataFrame({
    "Model": [
        "Linear Regression",
        "Decision Tree",
        "Random Forest"
    ],
    "R² Score": [
        "50.73%",
        "64.64%",
        "68.21%"
    ],
    "MAE (Lakhs)": [
        42.24,
        35.70,
        32.78
    ],
    "RMSE (Lakhs)": [
        102.64,
        86.96,
        82.45
    ]
})

st.dataframe(
    comparison_data,
    use_container_width=True,
    hide_index=True
)

st.markdown(
    """
    <div class="info-card">
        <b>Experiment finding:</b> Random Forest achieved the
        highest R² score and lowest MAE and RMSE among the
        three algorithms in this comparison. The deployed
        application still uses its existing Linear Regression model.
    </div>
    """,
    unsafe_allow_html=True
)

# ==================================================
# ABOUT PROJECT
# ==================================================

st.divider()

st.markdown(
    '<div class="section-title">📘 About the Project</div>',
    unsafe_allow_html=True
)

about1, about2 = st.columns(2)

with about1:

    with st.container(border=True):

        st.markdown("### 🏡 Project Overview")

        st.write(
            "This project predicts residential property prices "
            "in Bengaluru using machine learning."
        )

        st.write("**Input features:**")

        st.markdown("""
        - Property location
        - Total square feet
        - Number of bedrooms
        - Number of bathrooms
        """)

with about2:

    with st.container(border=True):

        st.markdown("### ⚙️ Technology Stack")

        st.markdown("""
        - Python
        - Pandas and NumPy
        - Scikit-learn
        - Linear Regression
        - Decision Tree
        - Random Forest
        - Streamlit
        - Matplotlib and Seaborn
        """)

# ==================================================
# FOOTER
# ==================================================

st.divider()

st.markdown("""
<div class="footer">
    <b>Bengaluru Home Price Predictor</b>
    <br>
    Built with ❤️ using Python, Streamlit and Machine Learning
</div>
""", unsafe_allow_html=True)
