import pandas as pd 

df = pd.read_csv('C:\\Users\\Risha\\PycharmProjects\\fake_news\\data.csv').dropna()
df.head()

df = df.drop_duplicates('Body')
df['text'] = df['Body'] + ' ' + df['Headline']


import pandas as pd
import numpy as np
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, GlobalAveragePooling1D, Dense, Input, Layer
from tensorflow.keras.optimizers import Adam
import tensorflow as tf
from tensorflow.keras.layers import MultiHeadAttention

tokenizer = Tokenizer()
tokenizer.fit_on_texts(df['text'])
sequences = tokenizer.texts_to_sequences(df['text'])
max_sequence_length = max(len(x) for x in sequences)
sequences_padded = pad_sequences(sequences, maxlen=max_sequence_length)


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

history = model.fit(sequences_padded, labels, epochs=12, batch_size=16, validation_split=0.1)


import matplotlib.pyplot as plt

acc = history.history['accuracy']
val_acc = history.history['val_accuracy']
loss = history.history['loss']
val_loss = history.history['val_loss']

epochs = range(1, len(acc) + 1)

plt.figure(figsize=(12, 6))
plt.subplot(1, 2, 1)
plt.plot(epochs, acc, 'bo', label='Dokładność treningowa')
plt.plot(epochs, val_acc, 'b', label='Dokładność walidacyjna')
plt.title('Dokładność treningowa i walidacyjna')
plt.xlabel('Epoki')
plt.ylabel('Dokładność')
plt.legend()