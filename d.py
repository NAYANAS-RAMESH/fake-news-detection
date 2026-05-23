from tensorflow.keras.models import load_model

# Load the saved model
loaded_model = load_model("fake_news_cnn_model.h5")
print("Model loaded successfully")