# Program 9.1: Linear Regression using TensorFlow 1.x

import tensorflow as tf

# ------------------------------------------------------
# Define Variables (Weights and Bias)
# ------------------------------------------------------
w = tf.Variable([0.2], dtype=tf.float32)
b = tf.Variable([-0.2], dtype=tf.float32)

# ------------------------------------------------------
# Define Placeholder for Input
# ------------------------------------------------------
x = tf.placeholder(tf.float32)

# ------------------------------------------------------
# Linear Model: y = w*x + b
# ------------------------------------------------------
linear_model = w * x + b

# ------------------------------------------------------
# Initialize Variables
# ------------------------------------------------------
init = tf.global_variables_initializer()

# ------------------------------------------------------
# Run Session
# ------------------------------------------------------
with tf.Session() as sess:
    sess.run(init)
    
    # Test the model with sample input
    test_input = [3, 4, 5, 6]
    predictions = sess.run(linear_model, {x: test_input})
    print("Predictions for input", test_input, ":", predictions)
