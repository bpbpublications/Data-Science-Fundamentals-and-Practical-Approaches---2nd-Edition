# Program 7.6:
# AutoML for MNIST using TensorFlow and Keras Tuner
# Finds the best CNN hyperparameters for digit classification

# Install: pip install keras-tuner

import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
import keras_tuner as kt

# ---------------------------
# Load and preprocess MNIST
# ---------------------------
(x_train, y_train), (x_test, y_test) = keras.datasets.mnist.load_data()

# Normalize and reshape
x_train = x_train.astype("float32") / 255.0
x_test  = x_test.astype("float32") / 255.0

x_train = x_train.reshape(-1, 28, 28, 1)
x_test  = x_test.reshape(-1, 28, 28, 1)

# -----------------------------------------
# Define HyperModel for AutoML experimentation
# -----------------------------------------
def build_model(hp):
    model = keras.Sequential()

    # Tunable Conv2D filters & kernel size
    model.add(layers.Conv2D(
        filters=hp.Int("filters", min_value=32, max_value=128, step=32),
        kernel_size=hp.Choice("kernel_size", values=[3, 5]),
        activation="relu",
        input_shape=(28, 28, 1)
    ))

    model.add(layers.MaxPooling2D(pool_size=2))
    model.add(layers.Flatten())

    # Tunable Dense layer
    model.add(layers.Dense(
        units=hp.Int("units", min_value=32, max_value=128, step=32),
        activation="relu"
    ))

    # Output layer
    model.add(layers.Dense(10, activation="softmax"))

    # Tunable learning rate
    model.compile(
        optimizer=keras.optimizers.Adam(
            hp.Choice("learning_rate", values=[1e-2, 1e-3, 1e-4])
        ),
        loss="sparse_categorical_crossentropy",
        metrics=["accuracy"],
    )
    return model

# -----------------------------------------
# Initialize Keras Tuner
# -----------------------------------------
tuner = kt.RandomSearch(
    build_model,
    objective="val_accuracy",
    max_trials=5,
    executions_per_trial=2,
    directory="my_dir",
    project_name="mnist_automl"
)

# -----------------------------------------
# Run hyperparameter tuning
# -----------------------------------------
tuner.search(x_train, y_train, epochs=5, validation_split=0.2)

# Retrieve the best hyperparameters
best_hps = tuner.get_best_hyperparameters(num_trials=1)[0]

print(f"""
Optimal Hyperparameters discovered:
- Conv2D filters        : {best_hps.get('filters')}
- Conv2D kernel size    : {best_hps.get('kernel_size')}
- Dense layer units     : {best_hps.get('units')}
- Learning rate         : {best_hps.get('learning_rate')}
""")

# -----------------------------------------
# Build and train the best model
# -----------------------------------------
best_model = tuner.hypermodel.build(best_hps)

history = best_model.fit(
    x_train, y_train,
    epochs=10,
    validation_split=0.2
)

# -----------------------------------------
# Evaluate
# -----------------------------------------
test_loss, test_acc = best_model.evaluate(x_test, y_test)
print(f"Test Accuracy: {test_acc}")
