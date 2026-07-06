from django.shortcuts import render
from django.core.files.storage import FileSystemStorage
import tensorflow as tf
import numpy as np
from PIL import Image
import os

# BASE DIR
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Load model ONCE
model_path = os.path.join(BASE_DIR, "model", "plant_model.keras")
model = tf.keras.models.load_model(model_path)

# Load labels safely (IMPORTANT FIX)
labels_path = os.path.join(BASE_DIR, "model", "labels.txt")
with open(labels_path, "r") as f:
    labels = f.read().splitlines()


def home(request):
    return render(request, "home.html")


def upload(request):
    if request.method == "POST" and request.FILES.get("image"):
        image = request.FILES["image"]

        fs = FileSystemStorage()
        filename = fs.save(image.name, image)
        file_path = fs.path(filename)

        # Preprocess image
        img = Image.open(file_path).resize((224, 224))
        img = np.array(img) / 255.0
        img = np.expand_dims(img, axis=0)

        # Prediction
        prediction = model.predict(img)
        class_index = np.argmax(prediction)

        disease = labels[class_index]
        confidence = float(np.max(prediction)) * 100

        return render(request, "result.html", {
            "disease": disease,
            "confidence": round(confidence, 2)
        })

    return render(request, "upload.html")


def about(request):
    return render(request, "about.html")


def contact(request):
    return render(request, "contact.html")


def result(request):
    return render(request, "result.html")