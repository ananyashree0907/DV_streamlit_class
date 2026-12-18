
import streamlit as st

st.title("🧮 My Calculator")
st.write("Simple Calculator using Python and Streamlit")

# Input numbers
num1 = st.number_input("Enter first number", value=0.0)
num2 = st.number_input("Enter second number", value=0.0)

# Select operation
operation = st.selectbox(
    "Select Operation",
    ["Addition", "Subtraction", "Multiplication", "Division"]
)

# Calculate button
if st.button("Calculate"):

    if operation == "Addition":
        result = num1 + num2
        st.success(f"Result = {result}")

    elif operation == "Subtraction":
        result = num1 - num2
        st.success(f"Result = {result}")

    elif operation == "Multiplication":
        result = num1 * num2
        st.success(f"Result = {result}")

    elif operation == "Division":
        if num2 != 0:
            result = num1 / num2
            st.success(f"Result = {result}")
        else:
            st.error("Cannot divide by zero!")
