import streamlit as st

# Page settings
st.set_page_config(page_title="Exam Anxiety Detector", page_icon="🧠")

# Background style
page_bg = """
<style>
.stApp {
background: linear-gradient(to right, #e3f2fd, #ffffff);
}
</style>
"""

st.markdown(page_bg, unsafe_allow_html=True)

# Title
st.markdown("<h1 style='text-align: center;'>🧠 Exam Anxiety Detector</h1>", unsafe_allow_html=True)

# Description
st.markdown("<p style='text-align: center;'>This AI system detects exam anxiety from student sentences.</p>", unsafe_allow_html=True)

st.write("")

# Input box
text = st.text_area("✏ Enter your sentence here:")

# Button
if st.button("🔍 Predict Result"):
    
    if text == "":
        st.warning("⚠ Please enter a sentence first")
        
    elif "nervous" in text.lower() or "anxious" in text.lower() or "worried" in text.lower():
        st.error("⚠ Anxiety Detected")
        
    else:
        st.success("✅ No Anxiety Detected")

# Footer
st.write("")
st.markdown("<hr>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;'>AI Mini Project - Exam Anxiety Detection</p>", unsafe_allow_html=True)