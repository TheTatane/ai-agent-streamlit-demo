import streamlit as st
from utils.file import save_file

# Set page title
st.title("PDF Previewer")

if "history_pdf" not in st.session_state:
    st.session_state.history_pdf = []

# File uploader widget
uploaded_file = st.file_uploader("Upload a PDF file", type="pdf")

# Preview if a PDF has been uploaded
if uploaded_file is not None:
    st.session_state.history_pdf = uploaded_file
    save_file([uploaded_file])
    st.pdf(uploaded_file, height=650)
