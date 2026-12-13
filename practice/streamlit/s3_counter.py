import streamlit as st

st.title("Counter App")

if "count" not in st.session_state:
    st.session_state.count = 0

st.write("Count:", st.session_state.count)

if st.button("+1"):
    st.session_state.count += 1

if st.button("-1"):
    st.session_state.count -= 1

if st.button("Reset"):
    st.session_state.count = 0