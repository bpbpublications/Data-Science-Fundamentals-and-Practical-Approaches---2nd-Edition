# Program 9.2: Linear Regression with Loss Function using TensorFlow 1.x

import tensorflow as tf

# ------------------------------------------------------
# Define Variables (Weights and Bias)
# ------------------------------------------------------
w = tf.Variable([0.2], dtype=tf.float32)
b = tf.Variable([-0.2], dtype=tf.float32)

# ------------------------------------------------------
# Define Placeholders for Inputs and True Outputs
# ------------------------------------------------------
x = tf.placeholder(tf.float32)
y_true = tf.placeholder(tf.float32)

# ------------------------------------------------------
# Define Linear Model: y = w*x + b
# ------------------------------------------------------
linear_model = w * x + b

# ------------------------------------------------------
# Define Loss Function (Sum of Squared Errors)
# ------------------------------------------------------
error = linear_model - y_true
squared_errors = tf.square(error)
loss = tf.reduce_sum(squared_errors)

# ------------------------------------------------------
# Initialize Variables
# ------------------------------------------------------
init = tf.global_variables_initializer()

# ------------------------------------------------------
# Run Session
# ------------------------------------------------------
with tf.Session() as sess:
    sess.run(init)
    
    # Test the model with sample input and true outputs
    x_input = [5, 1, 3, 2]
    y_input = [4, 8, 4, 8]
    
    total_loss = sess.run(loss, {x: x_input, y_true: y_input})
    print("Loss for input", x_input, "and true output", y_input, ":", total_loss)
