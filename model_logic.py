import tensorflow as tf
from tensorflow.keras.applications.mobilenet_v2 import MobileNetV2, preprocess_input, decode_predictions
from tensorflow.keras.preprocessing import image
import numpy as np
import io
from PIL import Image

# Load the pre-trained model once
model = MobileNetV2(weights='imagenet')

# A real project needs a mapping of labels to calories
FOOD_DATABASE = {
    "Granny_Smith": {"calories": 52, "protein": 0.3, "carbs": 14},
    "banana": {"calories": 89, "protein": 1.1, "carbs": 23},
    "pizza": {"calories": 266, "protein": 11, "carbs": 33},
    "cheeseburger": {"calories": 303, "protein": 15, "carbs": 30},
    "hotdog": {"calories": 290, "protein": 10, "carbs": 26},
    "ice_cream": {"calories": 207, "protein": 3.5, "carbs": 24},
}

def predict_food(image_bytes):
    # Convert bytes to PIL Image
    img = Image.open(io.BytesIO(image_bytes)).convert('RGB')
    img = img.resize((224, 224))
    
    # Preprocess for MobileNetV2
    x = image.img_to_array(img)
    x = np.expand_dims(x, axis=0)
    x = preprocess_input(x)

    # Predict
    preds = model.predict(x)
    results = decode_predictions(preds, top=3)[0]
    
    # Check if the top prediction is in our calorie database
    top_label = results[0][1]
    
    # Default data if food isn't in our specific calorie map
    nutrition = FOOD_DATABASE.get(top_label, {"calories": 150, "protein": 5, "carbs": 20})
    
    return {
        "label": top_label.replace("_", " "),
        "confidence": float(results[0][2]),
        "nutrition": nutrition
    }