# Program 7.4 : Saving TensorFlow Model and Converting to TFLite Format

import tensorflow as tf

# ---------------------------
# Step 1: Save TensorFlow Model
# ---------------------------
model.save("model_saved")

# ---------------------------
# Step 2: Convert SavedModel to TFLite
# ---------------------------
converter = tf.lite.TFLiteConverter.from_saved_model("model_saved")
tflite_model = converter.convert()

# ---------------------------
# Step 3: Save the TFLite Model
# ---------------------------
with open("model.tflite", "wb") as f:
    f.write(tflite_model)
