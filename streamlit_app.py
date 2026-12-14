import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Gibaso Safaris — Director Review", layout="wide")

st.markdown(
    """
    <style>
        .block-container { padding: 0 !important; max-width: 100% !important; }
        header, footer { visibility: hidden; }
    </style>
    """,
    unsafe_allow_html=True,
)

components.iframe("https://gibaso-safaris.vercel.app", height=950, scrolling=True)
