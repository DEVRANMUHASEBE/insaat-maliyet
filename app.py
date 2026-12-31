"""Devran İnşaat Excel Hazırlayıcı için isteğe bağlı Streamlit girişi."""
from pathlib import Path

import streamlit as st

st.set_page_config(page_title="Devran | İnşaat Excel Hazırlayıcı", layout="wide")
st.iframe(Path(__file__).with_name("index.html"), height=950)
