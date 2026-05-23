import pickle
from tensorflow.keras.models import load_model

model = load_model("model.h5")

with open("tokenizer.pkl", "rb") as f:
    tokenizer = pickle.load(f)