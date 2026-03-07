# Program 8.8: Time Series Data Forecasting using LSTM Network

import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import MinMaxScaler
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense

# ------------------------------------------------------
# Generate Synthetic Sine Wave Data
# ------------------------------------------------------
timesteps = np.linspace(0, 100, 1000)
data = np.sin(timesteps)

# Plot first 100 timesteps
plt.figure(figsize=(10, 4))
plt.plot(timesteps[:100], data[:100], label="Sine Wave (First 100 Steps)")
plt.xlabel("Time")
plt.ylabel("Value")
plt.legend()
plt.show()

# ------------------------------------------------------
# Scale Data to [0,1] for Stable Training
# ------------------------------------------------------
scaler = MinMaxScaler(feature_range=(0, 1))
data_scaled = scaler.fit_transform(data.reshape(-1, 1))

# ------------------------------------------------------
# Convert Time-Series to Supervised Format
# ------------------------------------------------------
def create_dataset(data, window_size=20):
    X, y = [], []
    for i in range(len(data) - window_size):
        X.append(data[i:i+window_size])
        y.append(data[i+window_size])
    return np.array(X), np.array(y)

window_size = 20
X, y = create_dataset(data_scaled, window_size=window_size)

# Split into training and testing sets
split = int(0.8 * len(X))
X_train, X_test = X[:split], X[split:]
y_train, y_test = y[:split], y[split:]

# ------------------------------------------------------
# Build LSTM Model
# ------------------------------------------------------
model = Sequential([
    LSTM(50, activation='tanh', input_shape=(window_size, 1)),
    Dense(1)
])
model.compile(optimizer='adam', loss='mse')
model.summary()

# ------------------------------------------------------
# Train the Model
# ------------------------------------------------------
history = model.fit(
    X_train, y_train,
    epochs=50,
    batch_size=32,
    validation_split=0.1,
    verbose=1
)

# Plot training and validation loss
plt.figure(figsize=(10, 4))
plt.plot(history.history['loss'], label='Training Loss')
plt.plot(history.history['val_loss'], label='Validation Loss')
plt.xlabel("Epochs")
plt.ylabel("MSE Loss")
plt.legend()
plt.show()

# ------------------------------------------------------
# Single-Step Forecasting
# ------------------------------------------------------
y_pred = model.predict(X_test)
y_pred = scaler.inverse_transform(y_pred)
y_test_scaled = scaler.inverse_transform(y_test)

plt.figure(figsize=(10, 4))
plt.plot(y_test_scaled[:100], label="Actual")
plt.plot(y_pred[:100], label="LSTM Prediction")
plt.xlabel("Time Step")
plt.ylabel("Value")
plt.legend()
plt.show()

# ------------------------------------------------------
# Multi-Step Forecasting (10 Future Steps)
# ------------------------------------------------------
current_window = X_test[-1]
predictions = []

for _ in range(10):
    next_pred = model.predict(current_window.reshape(1, window_size, 1))
    predictions.append(next_pred[0, 0])
    current_window = np.roll(current_window, -1)
    current_window[-1] = next_pred

# Plot multi-step forecast
plt.figure(figsize=(10, 4))
plt.plot(y_test_scaled[-50:], label="Actual History")
plt.plot(
    range(50, 60),
    scaler.inverse_transform(np.array(predictions).reshape(-1, 1)),
    label="10-Step Forecast",
    linestyle='--',
    marker='o'
)
plt.xlabel("Time Step")
plt.ylabel("Value")
plt.legend()
plt.show()
