import streamlit as st
st.set_page_config(page_title="Streamlit Test", page_icon="😎",
layout = "wide"  )
st.title("Basic Streamlit UI Skeleton")
st.markdown("""
**What you will do in this task:**
- Build a basic interface (Title, Sidebar, Columns).
-    Use common widgets (Buttons, Slider, SelectBox, Radio, File Uploader, Text input).
            Prepare input/output panels for later tasks. """  )
st.sidebar.header("Controls")
model_choice = st.sidebar.selectbox("Tool category", ["None", "Vision", "NLP", "Data"])
confidence = st.sidebar.slider("Confidence / Threshold", 0.0, 1.0, 0.5, 0.05)
mode = st.sidebar.radio("Mode", ["  Simple", "Advanced"])
show_extra = st.sidebar.checkbox("Show extra options")

col_in, col_out = st.columns(2)
with col_in:
    st.subheader("Input Panel")
    uploaded_img = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])
    text_in = st.text_input("Enter text")
    run_clicked = st.button("Run")
with col_out:
    st.subheader("Output Panel")
    st.info("Results will appear here (image/text).")
    if uploaded_img:
        st.image(uploaded_img, caption="Uploaded Image",
use_container_width=True)
    if text_in:
        st.write(f"Text received: **{text_in}**")
st.success("UI skeleton is ready - you can plug AI features in the next tasks.")
