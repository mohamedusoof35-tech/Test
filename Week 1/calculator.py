
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Smart Calculator",
    page_icon="🧮",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #101025, #25204a);
    color: white;
}

.title {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
    color: #c4a5ff;
}

.subtitle {
    text-align: center;
    color: #b8b8d1;
    font-size: 16px;
}

.result {
    background: #242044;
    padding: 25px;
    border-radius: 15px;
    text-align: center;
    border: 1px solid #8b5cf6;
    margin-top: 20px;
}

.result h2 {
    color: #a78bfa;
    font-size: 32px;
}

.stButton button {
    width: 100%;
    height: 50px;
    border-radius: 12px;
    background: linear-gradient(90deg, #7c3aed, #a855f7);
    color: white;
    font-weight: bold;
    border: none;
}

.stButton button:hover {
    background: #c084fc;
    color: black;
}
</style>
""", unsafe_allow_html=True)

# Title
st.markdown(
    '<div class="title">🧮 SMART CALCULATOR</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Calculate Smarter. Calculate Faster.</div>',
    unsafe_allow_html=True
)

st.write("")

# Session state
if "history" not in st.session_state:
    st.session_state.history = []

# Input numbers
col1, col2 = st.columns(2)

with col1:
    num1 = st.number_input(
        "Enter First Number",
        value=0.0
    )

with col2:
    num2 = st.number_input(
        "Enter Second Number",
        value=0.0
    )

# Operation selection
operation = st.selectbox(
    "Choose Operation",
    ["Addition (+)", "Subtraction (-)",
     "Multiplication (*)", "Division (/)",
     "Modulus (%)", "Power (**)", "Floor Division (//)"]
)

# Calculate button
if st.button("✨ CALCULATE NOW"):

    try:
        if operation == "Addition (+)":
            result = num1 + num2

        elif operation == "Subtraction (-)":
            result = num1 - num2

        elif operation == "Multiplication (*)":
            result = num1 * num2

        elif operation == "Division (/)":
            result = num1 / num2

        elif operation == "Modulus (%)":
            result = num1 % num2

        elif operation == "Power (**)":
            result = num1 ** num2

        elif operation == "Floor Division (//)":
            result = num1 // num2

        st.markdown(
            f"""
            <div class="result">
                <p>YOUR RESULT</p>
                <h2>{result:,.6g}</h2>
            </div>
            """,
            unsafe_allow_html=True
        )

        # Save history
        st.session_state.history.append(
            f"{num1} {operation} {num2} = {result}"
        )

    except ZeroDivisionError:
        st.error("⚠️ Cannot divide by zero!")

    except OverflowError:
        st.error("⚠️ Result is too large!")

    except Exception as e:
        st.error(f"Something went wrong: {e}")

# Calculation History
st.write("---")

st.subheader("📜 Calculation History")

if st.session_state.history:

    for item in reversed(st.session_state.history):
        st.info(item)

    if st.button("🗑️ Clear History"):
        st.session_state.history = []
        st.rerun()

else:
    st.caption("No calculations yet. Start calculating!")

# Footer
st.write("---")

st.markdown(
    "<center>💜 Designed with Python & Streamlit</center>",
    unsafe_allow_html=True
)
