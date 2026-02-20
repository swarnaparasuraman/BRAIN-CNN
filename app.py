import streamlit as st
import cv2
import numpy as np
from tensorflow.keras.models import load_model
from PIL import Image
import os

# Get the directory where the script is located
script_dir = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(script_dir, "brain_tumor_model.h5")

model = load_model(model_path)

st.title("🧠 Brain Tumor Detection")
st.markdown("Upload an MRI scan image to check for tumor.")

uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "png", "jpeg"])

if uploaded_file is not None:
    # ✅ Convert image to RGB
    img = Image.open(uploaded_file).convert('RGB')
    st.image(img, caption='🖼 Uploaded MRI Image', width=300)

    # ✅ Preprocess the image
    img = img.resize((100, 100))
    img_array = np.array(img) / 255.0
    img_array = img_array.reshape(1, 100, 100, 3)  # ✅ This will now work


    if st.button("Detect Tumor"):
        prediction = model.predict(img_array)
        if prediction[0][0] > 0.5:
            st.error("🔴 Tumor Detected")
        else:
            st.success("🟢 No Tumor Detected")
