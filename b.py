import pandas as pd
import numpy as np
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.models import Sequential, load_model
from tensorflow.keras.layers import Embedding, GlobalAveragePooling1D, Dense, Input, Layer
from tensorflow.keras.optimizers import Adam
import tensorflow as tf
from tensorflow.keras.layers import MultiHeadAttention

# Define and load data
df = pd.read_csv('C:\\Users\\Risha\\PycharmProjects\\fake_news\\data.csv').dropna()
df = df.drop_duplicates('Body')
df['text'] = df['Body'] + ' ' + df['Headline']

# Preprocess text
tokenizer = Tokenizer()
tokenizer.fit_on_texts(df['text'])
sequences = tokenizer.texts_to_sequences(df['text'])
max_sequence_length = max(len(x) for x in sequences)
sequences_padded = pad_sequences(sequences, maxlen=max_sequence_length)


# Define the model
class SelfAttention(Layer):
    def __init__(self, embed_dim, num_heads):
        super(SelfAttention, self).__init__()
        self.multi_head_attention = MultiHeadAttention(num_heads=num_heads, key_dim=embed_dim)

    def call(self, inputs):
        return self.multi_head_attention(inputs, inputs)


model = Sequential([
    Input(shape=(max_sequence_length,)),
    Embedding(input_dim=len(tokenizer.word_index) + 1, output_dim=100),
    SelfAttention(embed_dim=100, num_heads=2),
    GlobalAveragePooling1D(),
    Dense(2, activation='softmax')
])

model.compile(optimizer=Adam(), loss='categorical_crossentropy', metrics=['accuracy'])
labels = pd.get_dummies(df['Label']).values

# Train the model
history = model.fit(sequences_padded, labels, epochs=1, batch_size=16, validation_split=0.1)

# Save the model after training
model.save('fake_news_model.h5')


# Function to load the model and predict fake or real news
def load_and_predict(text):
    # Load the trained model
    model = load_model('fake_news_model.h5')

    # Tokenize and pad the input text
    sequences = tokenizer.texts_to_sequences([text])
    sequences_padded = pad_sequences(sequences, maxlen=max_sequence_length)

    # Predict
    prediction = model.predict(sequences_padded)

    if prediction[0][0] > prediction[0][1]:
        return "Fake News"
    else:
        return "Real News"


# Test the function with an example
text = "The quick brown fox jumps over the lazy dog."  # Example input text
prediction = load_and_predict(text)
print(prediction)
