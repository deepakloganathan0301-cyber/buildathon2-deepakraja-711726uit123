import streamlit as st

st.title("📊 Marks Table")

col1, col2, col3 = st.columns(3)

maths = col1.number_input("Maths", min_value=0, max_value=100)
physics = col2.number_input("Physics", min_value=0, max_value=100)
chemistry = col3.number_input("Chemistry", min_value=0, max_value=100)

average = (maths + physics + chemistry) / 3

st.metric("Average", f"{average:.1f}")

data = {
    "Subject": ["Maths", "Physics", "Chemistry"],
    "Marks": [maths, physics, chemistry]
}

st.bar_chart(data, x="Subject", y="Marks")

if average >= 75:
    st.success("Excellent!")
    st.balloons()