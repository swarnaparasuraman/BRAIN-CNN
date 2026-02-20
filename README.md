# 🧠 Brain Tumor Detection using CNN

A deep learning application that detects brain tumors in MRI scan images using Convolutional Neural Networks (CNN) and Streamlit for the web interface.

## 🚀 Features

- **Deep Learning Model**: CNN-based brain tumor detection
- **Web Interface**: User-friendly Streamlit application
- **Real-time Prediction**: Upload MRI images and get instant results
- **Visual Feedback**: Clear indication of tumor presence or absence

## 🏗️ Project Structure

```
Project_Brain/
├── app.py                      # Streamlit web application
├── brain_tumor_model.h5         # Trained CNN model
├── tumor_cnn_model.ipynb       # Model training notebook
├── requirements.txt            # Python dependencies
├── data_set/                   # Training dataset
│   ├── NO/                     # Non-tumor MRI images
│   └── YES/                    # Tumor MRI images
└── README.md                   # Project documentation
```

## 🔧 Installation

1. **Clone the repository**
   ```bash
   git clone <your-repository-url>
   cd Project_Brain
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   streamlit run app.py
   ```

## 💻 Usage

1. Open your web browser and go to the Streamlit application URL (usually `http://localhost:8501`)
2. Upload an MRI brain scan image (JPG, PNG, or JPEG format)
3. Click the "Detect Tumor" button
4. View the prediction result:
   - 🔴 **Red**: Tumor detected
   - 🟢 **Green**: No tumor detected

## 🧪 Model Details

- **Architecture**: Convolutional Neural Network (CNN)
- **Input Shape**: 100x100x3 (RGB images)
- **Dataset**: Brain MRI images classified as tumor/no tumor
- **Framework**: TensorFlow/Keras

## 📊 Model Training

The model training process is documented in `tumor_cnn_model.ipynb`. The notebook includes:
- Data preprocessing and augmentation
- CNN model architecture design
- Training and validation process
- Model evaluation and performance metrics

## 🛡️ Requirements

- Python 3.7+
- TensorFlow 2.x
- Streamlit
- OpenCV
- Pillow
- NumPy

## ⚠️ Disclaimer

This application is for educational and research purposes only. It should not be used as a substitute for professional medical diagnosis. Always consult qualified healthcare professionals for medical advice.

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/new-feature`)
3. Commit your changes (`git commit -am 'Add new feature'`)
4. Push to the branch (`git push origin feature/new-feature`)
5. Open a Pull Request

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 👨‍💻 Author

Created with ❤️ for brain tumor detection research.

---

**Note**: Make sure to have sufficient computational resources for model training and inference, especially when working with medical imaging data.