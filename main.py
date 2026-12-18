import streamlit as st
x=st.radio('Are you a student',
           options=['Yes','No'])
if x=='Yes':
    st.write("Student")
else:
    st.write('Not Student')
st.title('Loan Approval App')

name = st.text_input("Enter your name")

salary = st.number_input("Enter your salary")

if st.button("Check Loan Approval"):

    if name == "":
        st.warning("Please enter your name")

    elif salary >= 30000:
        st.success("Congratulations " + name + "! Your loan is approved.")
        st.balloons()

    else:
        st.error("Sorry " + name + "! Your loan is rejected.")