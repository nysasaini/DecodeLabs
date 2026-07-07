# ==========================================
# Animal Image Recognition System
# Project 4 - DecodeLabs
# ==========================================

import os
import numpy as np

from tensorflow.keras.preprocessing import image
from tensorflow.keras.applications.mobilenet_v2 import (
    MobileNetV2,
    preprocess_input,
    decode_predictions
)

print("=" * 60)
print("        ANIMAL IMAGE RECOGNITION SYSTEM")
print("=" * 60)

# Load the pre-trained model
print("\nLoading AI model...")
model = MobileNetV2(weights="imagenet")
print("Model loaded successfully!")

while True:

    print("\nAvailable Images:")

    # Show all images in sample_images folder
    for file in os.listdir("sample_images"):
        print("•", file)

    image_name = input(
        "\nEnter image name (or type 'exit'): "
    ).strip()

    if image_name.lower() == "exit":
        print("\nThank you for using the Image Recognition System!")
        break

    image_path = os.path.join("sample_images", image_name)

    if not os.path.exists(image_path):
        print("\nImage not found. Please try again.")
        continue

    # Load image
    img = image.load_img(image_path, target_size=(224, 224))

    # Convert image into array
    img_array = image.img_to_array(img)

    # Add batch dimension
    img_array = np.expand_dims(img_array, axis=0)

    # Preprocess image
    img_array = preprocess_input(img_array)

    # Predict
    predictions = model.predict(img_array, verbose=0)

    # Decode predictions
    results = decode_predictions(predictions, top=3)[0]

    print("\nTop Predictions:\n")

    for _, label, confidence in results:
        print(f"{label.replace('_', ' ').title()} : {confidence * 100:.2f}%")