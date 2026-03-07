# Program 7.3 : CNN snippet for Image Classification using CIFAR-10 Dataset

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense
from tensorflow.keras.datasets import cifar10

# ---------------------------
# Step 1: Load and Normalize Data
# ---------------------------
(x_train, y_train), (x_test, y_test) = cifar10.load_data()

# Normalize pixel values
x_train = x_train / 255.0
x_test = x_test / 255.0

# ---------------------------
# Step 2: Build CNN Model
# ---------------------------
model = Sequential([
    Conv2D(32, (3, 3), activation='relu', input_shape=(32, 32, 3)),
    MaxPooling2D(pool_size=(2, 2)),
    Flatten(),
    Dense(64, activation='relu'),
    Dense(10, activation='softmax')   # 10 classes in CIFAR-10
])

# ---------------------------
# Step 3: Compile Model
# ---------------------------
model.compile(
    optimizer='adam',
    loss='sparse_categorical_crossentropy',
    metrics=['accuracy']
)

# ---------------------------
# Step 4: Train the Model
# ---------------------------
model.fit(
    x_train,
    y_train,
    epochs=10,
    validation_split=0.2
)
