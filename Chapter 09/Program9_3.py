# Program 9.3: Linear Regression with Gradient Descent Optimizer using TensorFlow 1.x

import tensorflow as tf

# ------------------------------------------------------
# Define Variables (Weights, Bias, Learning Rate)
# ------------------------------------------------------
w = tf.Variable([0.2], dtype=tf.float32)
b = tf.Variable([-0.2], dtype=tf.float32)
learning_rate = tf.Variable(0.01)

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
squared_error = tf.square(error)
loss = tf.reduce_sum(squared_error)

# ------------------------------------------------------
# Define Optimizer (Gradient Descent)
# ------------------------------------------------------
optimizer = tf.train.GradientDescentOptimizer(learning_rate)
train_step = optimizer.minimize(loss)

# ------------------------------------------------------
# Initialize Variables
# ------------------------------------------------------
init = tf.global_variables_initializer()
init_local = tf.local_variables_initializer()

# ------------------------------------------------------
# Run Session
# ------------------------------------------------------
with tf.Session() as sess:
    sess.run(init)
    sess.run(init_local)
    
    # Training loop
    for i in range(500):
        sess.run(train_step, {x: [5, 1, 3, 2], y_true: [4, 8, 4, 8]})
    
    # Display optimized weights and bias
    trained_w, trained_b = sess.run([w, b])
    print("Trained Weight:", trained_w)
    print("Trained Bias:", trained_b)
