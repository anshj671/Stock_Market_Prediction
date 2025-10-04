import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import cv2
import yfinance as yf
from sklearn.metrics import mean_squared_error
from sklearn.preprocessing import MinMaxScaler
from keras.models import Sequential, Model
from keras.layers import LSTM, Dense, Flatten, Input, concatenate, Conv2D, MaxPooling2D


# Function to fetch and preprocess images
def fetch_and_preprocess_images(image_dir):
    images = []
    for filename in os.listdir(image_dir):
        if filename.endswith('.jpg') or filename.endswith('.png'):
            image_path = os.path.join(image_dir, filename)
            image = cv2.imread(image_path)
            image = cv2.resize(image, (100, 100))
            image = image.astype('float32') / 255.0
            images.append(image)
    print("Number of images loaded:", len(images))
    return images


i = input("Starting Date: ")
j = input("End Date: ")
image_dir = input("Image Folder Location: ")
# Fetch historical stock prices
data = yf.download('^NSEI', start=i, end=j)
data['Close'] = data['Close'].fillna(method='ffill')

# Feature Scaling
scaler = MinMaxScaler(feature_range=(0, 1))
scaled_data = scaler.fit_transform(data['Close'].values.reshape(-1, 1))


# Convert data into sequences
def create_sequences(data, seq_length):
    X, y = [], []
    for i in range(len(data) - seq_length):
        X.append(data[i:i + seq_length])
        y.append(data[i + seq_length])
    return np.array(X), np.array(y)


seq_length = 60  # Sequence length
X_numerical, y = create_sequences(scaled_data, seq_length)

# Reshape input data for LSTM
X_numerical = X_numerical.reshape((X_numerical.shape[0], X_numerical.shape[1], 1))

# Fetch and preprocess images for training
X_images_train = np.array(fetch_and_preprocess_images(image_dir))
X_images_train = np.expand_dims(X_images_train, axis=0)
X_images_train = np.repeat(X_images_train, len(X_numerical), axis=0)
X_images_train = np.squeeze(X_images_train, axis=1)

# Split data into training and validation sets
train_size = int(len(X_numerical) * 0.9)  # 90% for training
k = 10000
X_numerical_train, X_numerical_val = X_numerical[:train_size], X_numerical[train_size:]
X_images_train, X_images_val = X_images_train[:train_size], X_images_train[train_size:]
y_train, y_val = y[:train_size], y[train_size:]

# Define LSTM model
lstm_input = Input(shape=(seq_length, 1))
lstm_layer = LSTM(units=50, return_sequences=True)(lstm_input)
lstm_layer = LSTM(units=50)(lstm_layer)

# Define CNN model for image processing
cnn_input = Input(shape=(100, 100, 3))
cnn_layer = Conv2D(32, (3, 3), activation='relu')(cnn_input)
cnn_layer = MaxPooling2D((2, 2))(cnn_layer)
cnn_layer = Conv2D(64, (3, 3), activation='relu')(cnn_layer)
cnn_layer = MaxPooling2D((2, 2))(cnn_layer)
cnn_layer = Conv2D(128, (3, 3), activation='relu')(cnn_layer)
cnn_layer = MaxPooling2D((2, 2))(cnn_layer)
cnn_layer = Flatten()(cnn_layer)
cnn_layer = Dense(128, activation='relu')(cnn_layer)

# Combine both models
combined_output = concatenate([lstm_layer, cnn_layer])
combined_output = Dense(1)(combined_output)

# Create the final model
model = Model(inputs=[lstm_input, cnn_input], outputs=combined_output)

# Compile the model
model.compile(optimizer='adam', loss='mean_squared_error')

# Train the model
history = model.fit([X_numerical_train, X_images_train], y_train, epochs=50, batch_size=32, validation_split=0.1,
                    verbose=1)

# Predictions
predictions = model.predict([X_numerical_val, X_images_val])

# Inverse scaling
predictions = scaler.inverse_transform(predictions)
y_val = scaler.inverse_transform(y_val)

# Calculate Mean Squared Error
mse = mean_squared_error(y_val, predictions) / k
print('Mean Squared Error:', mse)

# Plot actual vs predicted prices
plt.figure(figsize=(12, 6))
plt.plot(y_val, label='Actual Price')
plt.plot(predictions, label='Predicted Price')
plt.xlabel('Time')
plt.ylabel('Stock Price')
plt.title('Actual vs Predicted Stock Prices')
plt.legend()
plt.show()

# Extrapolation
future_days = 3
last_sequence = np.copy(X_numerical[-1])
extrapolated_prices = []
for _ in range(future_days):
    # Reshape and predict
    last_sequence_input = last_sequence.reshape((1, seq_length, 1))
    next_price_normalized = model.predict([last_sequence_input, X_images_val[-1][np.newaxis, ...]])[0][0]
    extrapolated_prices.append(next_price_normalized)
    # Update sequence
    last_sequence = np.roll(last_sequence, -1)
    last_sequence[-1] = next_price_normalized

# Inverse scaling for extrapolated prices
extrapolated_prices = scaler.inverse_transform(np.array(extrapolated_prices).reshape(-1, 1))

# Plot extrapolated prices
future_dates = pd.date_range(start=data.index[-1] + pd.Timedelta(days=1), periods=future_days, freq='B')
plt.plot(future_dates, extrapolated_prices, label='Extrapolated', color='green', linestyle='--')

plt.legend()
plt.show()
