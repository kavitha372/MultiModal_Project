from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
import numpy as np
import cv2
from tensorflow.keras.models import load_model

app = FastAPI()

# Allow frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load trained model
model = load_model("model.h5")

IMG_SIZE = 128

def preprocess_image(file_bytes):
    img_array = np.frombuffer(file_bytes, np.uint8)
    img = cv2.imdecode(img_array, cv2.IMREAD_COLOR)
    img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))
    img = img / 255.0
    img = np.expand_dims(img, axis=0)
    return img

@app.post("/predict")
async def predict(xray: UploadFile = File(...), ct: UploadFile = File(...)):
    xray_img = preprocess_image(await xray.read())
    ct_img = preprocess_image(await ct.read())

    pred = model.predict([xray_img, ct_img])[0][0]
    print("Prediction value:", pred)

    if pred >= 0.5:
        result = "COVID POSITIVE"
        confidence = pred
    else:
        result = "NORMAL"
        confidence = 1 - pred

    return {
        "prediction": result,
        "confidence": round(float(confidence) * 100, 2)
    }
