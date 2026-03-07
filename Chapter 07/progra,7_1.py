# Program 7.1 : Self-learning Autoencoder Implementation

# Library imports
import tensorflow as tf
from tensorflow.keras.models import Model
from tensorflow.keras.layers import Input, Dense
import matplotlib.pyplot as plt

# Define input image size (28x28 flattened) and latent space size
input_dim = 784   # MNIST flattened dimension
latent_dim = 64   # Latent space dimension

# ---------------------
# Encoder
# ---------------------
input_img = Input(shape=(input_dim,))
encoded = Dense(128, activation="relu")(input_img)
z = Dense(latent_dim, activation="relu")(encoded)

# ---------------------
# Decoder
# ---------------------
decoded = Dense(128, activation="relu")(z)
output_img = Dense(input_dim, activation="sigmoid")(decoded)

# ---------------------
# Autoencoder Model
# ---------------------
autoencoder = Model(input_img, output_img)
autoencoder.compile(optimizer="adam", loss="mse")

# ---------------------
# Load MNIST Data
# ---------------------
(x_train, _), (x_test, _) = tf.keras.datasets.mnist.load_data()

x_train = x_train.astype("float32") / 255.0
x_test = x_test.astype("float32") / 255.0

# Reshape to (samples, 784)
x_train = x_train.reshape((x_train.shape[0], -1))
x_test = x_test.reshape((x_test.shape[0], -1))

# ---------------------
# Train Autoencoder
# ---------------------
autoencoder.fit(
    x_train, x_train,
    epochs=10,
    batch_size=256,
    shuffle=True,
    validation_data=(x_test, x_test)
)

# ---------------------
# Evaluate the Model
# ---------------------
reconstructed_imgs = autoencoder.predict(x_test)

# ---------------------
# Visualization
# ---------------------
n = 10
plt.figure(figsize=(20, 4))

for i in range(n):
    # Original image
    ax = plt.subplot(2, n, i + 1)
    plt.imshow(x_test[i].reshape(28, 28), cmap="gray")
    plt.axis("off")
    
    # Reconstructed image
    ax = plt.subplot(2, n, i + 1 + n)
    plt.imshow(reconstructed_imgs[i].reshape(28, 28), cmap="gray")
    plt.axis("off")

plt.show()
