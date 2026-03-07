# Program 7.2 : Contrastive Self-learning Implementation

import tensorflow as tf
from tensorflow.keras import layers, models
from tensorflow.keras.applications import ResNet50
from tensorflow.keras.preprocessing.image import ImageDataGenerator

# ---------------------------------------------------------
# Step 1: Data Preparation
# ---------------------------------------------------------

# Data augmentation pipeline
data_augmentation = tf.keras.Sequential([
    layers.RandomResizedCrop(224),
    layers.RandomFlip("horizontal"),
    layers.RandomBrightness(0.2),
    layers.RandomContrast(0.2),
])

# Preprocess function to create two augmented views
def preprocess(image, label):
    augmented_1 = data_augmentation(image)
    augmented_2 = data_augmentation(image)
    return (augmented_1, augmented_2), label

# Load dataset
dataset = (
    tf.keras.utils.image_dataset_from_directory(
        "path_to_building_images",
        image_size=(224, 224),
        batch_size=32
    )
    .map(preprocess)
    .prefetch(buffer_size=tf.data.AUTOTUNE)
)

# ---------------------------------------------------------
# Step 2: Define Encoder + Projection Head
# ---------------------------------------------------------

def create_encoder_with_projection():
    base_model = ResNet50(
        include_top=False,
        pooling="avg",
        weights="imagenet"
    )

    # Unfreeze all layers for fine-tuning
    for layer in base_model.layers:
        layer.trainable = True

    inputs = layers.Input(shape=(224, 224, 3))
    features = base_model(inputs)

    # Projection head
    projection = layers.Dense(512, activation="relu")(features)
    projection = layers.Dense(128, activation=None)(projection)

    model = models.Model(inputs, projection)
    return model

encoder = create_encoder_with_projection()

# ---------------------------------------------------------
# Step 3: Contrastive Loss Function
# ---------------------------------------------------------

def contrastive_loss(embeddings_1, embeddings_2, temperature=0.5):
    """Compute contrastive loss for a batch."""
    batch_size = tf.shape(embeddings_1)[0]

    # Normalize embeddings
    embeddings_1 = tf.math.l2_normalize(embeddings_1, axis=1)
    embeddings_2 = tf.math.l2_normalize(embeddings_2, axis=1)

    # Combine embeddings
    embeddings = tf.concat([embeddings_1, embeddings_2], axis=0)

    # Similarity matrix
    similarity_matrix = tf.matmul(
        embeddings, embeddings, transpose_b=True
    ) / temperature

    # Create mask for positive pairs
    labels = tf.range(batch_size)
    labels = tf.concat([labels, labels], axis=0)
    mask = tf.cast(
        tf.equal(
            tf.expand_dims(labels, 1),
            tf.expand_dims(labels, 0)
        ), tf.float32
    )

    # Logits
    logits = tf.nn.softmax(similarity_matrix)
    positive_logits = tf.reduce_sum(mask * logits, axis=1)
    negative_logits = tf.reduce_sum((1 - mask) * logits, axis=1)

    # Loss
    loss = -tf.math.log(positive_logits / negative_logits)
    return tf.reduce_mean(loss)

# ---------------------------------------------------------
# Step 4: Training Loop
# ---------------------------------------------------------

optimizer = tf.keras.optimizers.Adam(learning_rate=3e-4)

@tf.function
def train_step(batch):
    (images_1, images_2), _ = batch

    with tf.GradientTape() as tape:
        embeddings_1 = encoder(images_1, training=True)
        embeddings_2 = encoder(images_2, training=True)
        loss = contrastive_loss(embeddings_1, embeddings_2)

    grads = tape.gradient(loss, encoder.trainable_variables)
    optimizer.apply_gradients(zip(grads, encoder.trainable_variables))

    return loss

# Training
epochs = 10
for epoch in range(epochs):
    total_loss = 0.0

    for batch in dataset:
        loss = train_step(batch)
        total_loss += loss.numpy()

    print(f"Epoch {epoch + 1}, Loss: {total_loss / len(dataset)}")

# ---------------------------------------------------------
# Step 5: Save Encoder Weights
# ---------------------------------------------------------

encoder.save_weights("contrastive_encoder_tf.h5")
