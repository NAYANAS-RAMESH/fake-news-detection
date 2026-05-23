import pandas as pd
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, Conv1D, GlobalMaxPooling1D, Dense
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences

# Load dataset
df = pd.read_csv("malayalam_news.csv")  # columns: text, label

tokenizer = Tokenizer(num_words=5000)
tokenizer.fit_on_texts(df['text'])

X = pad_sequences(tokenizer.texts_to_sequences(df['text']), maxlen=200)
y = df['label']

model = Sequential([
    Embedding(5000, 128, input_length=200),
    Conv1D(128, 5, activation='relu'),
    GlobalMaxPooling1D(),
    Dense(64, activation='relu'),
    Dense(1, activation='sigmoid')
])

model.compile(loss='binary_crossentropy', optimizer='adam', metrics=['accuracy'])
model.fit(X, y, epochs=5)

model.save("model.h5")