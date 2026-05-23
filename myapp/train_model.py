import pandas as pd
import numpy as np
import pickle
import re

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, Conv1D, GlobalMaxPooling1D, Dense

# -----------------------------
# 1. LOAD DATASET
# -----------------------------
# CSV format: text,label
# Example:
# "ഇത് വ്യാജ വാർത്തയാണ്",FAKE
# "കേരളത്തിൽ മഴ പെയ്യും",REAL

df = pd.read_csv("malayalam_news.csv")

# -----------------------------
# 2. CLEAN TEXT (Malayalam)
# -----------------------------
def clean_text(text):
    text = str(text)
    text = re.sub(r"[^\u0D00-\u0D7F\s]", "", text)  # keep Malayalam only
    return text

df["text"] = df["text"].apply(clean_text)

# -----------------------------
# 3. LABEL ENCODING
# -----------------------------
le = LabelEncoder()
df["label"] = le.fit_transform(df["label"])

# -----------------------------
# 4. TRAIN TEST SPLIT
# -----------------------------
X_train, X_test, y_train, y_test = train_test_split(
    df["text"], df["label"], test_size=0.2, random_state=42
)

# -----------------------------
# 5. TOKENIZATION
# -----------------------------
max_words = 5000
max_len = 200

tokenizer = Tokenizer(num_words=max_words)
tokenizer.fit_on_texts(X_train)

X_train_seq = tokenizer.texts_to_sequences(X_train)
X_test_seq = tokenizer.texts_to_sequences(X_test)

X_train_pad = pad_sequences(X_train_seq, maxlen=max_len, padding="post")
X_test_pad = pad_sequences(X_test_seq, maxlen=max_len, padding="post")

# -----------------------------
# 6. MODEL (CNN)
# -----------------------------
model = Sequential()
model.add(Embedding(max_words, 128, input_length=max_len))
model.add(Conv1D(128, 5, activation='relu'))
model.add(GlobalMaxPooling1D())
model.add(Dense(64, activation='relu'))
model.add(Dense(1, activation='sigmoid'))

model.compile(
    loss='binary_crossentropy',
    optimizer='adam',
    metrics=['accuracy']
)

# -----------------------------
# 7. TRAIN
# -----------------------------
model.fit(X_train_pad, y_train, epochs=5, batch_size=32, validation_data=(X_test_pad, y_test))

# -----------------------------
# 8. SAVE MODEL + TOKENIZER
# -----------------------------
model.save("fake_news_cnn_model.h5")

with open("tokenizer_ml.pkl", "wb") as f:
    pickle.dump(tokenizer, f)

with open("label_encoder_ml.pkl", "wb") as f:
    pickle.dump(le, f)

print("✅ Training completed and files saved!")