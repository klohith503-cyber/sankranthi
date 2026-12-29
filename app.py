
import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

st.set_page_config(
    page_title="Vijayawada Sankranti Virtual World",
    page_icon="🎉",
    layout="wide"
)

world_file = Path("static/world.html")

if not world_file.exists():
    st.error("3D World file not found!")
    st.stop()

html = world_file.read_text(encoding="utf-8")

st.markdown(
    "<h2 style='text-align:center'>🎉 Vijayawada Sankranti Virtual World</h2>",
    unsafe_allow_html=True
)

components.html(
    html,
    height=850,
    scrolling=True
)
