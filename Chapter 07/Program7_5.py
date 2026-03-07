# Program 7.5 : FastAPI Endpoint for Image Classification

from fastapi import FastAPI, File, UploadFile
from tensorflow.keras.models import load_model
import numpy as np
from PIL import Image

# Initialize FastAPI app
app = FastAPI()

# Load the trained Keras model
model = load_model("model_saved")

@app.post("/predict")
async def predict_image(file: UploadFile = File(...)):
    # Read and preprocess image
    image = Image.open(file.file).resize((32, 32))
    image = np.array(image, dtype=np.float32) / 255.0
    image = image.reshape(1, 32, 32, 3)

    # Perform prediction
    predictions = model.predict(image)

    # Return results as JSON serializable list
    return {"predictions": predictions.tolist()}
