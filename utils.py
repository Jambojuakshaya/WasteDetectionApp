import cv2
import numpy as np
import os
import time
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.image import img_to_array

model = load_model('model/waste_model.h5')
class_labels = ['cardboard', 'glass', 'metal', 'paper', 'plastic', 'trash']

def detect_waste(image_path):
    try:
        img = cv2.imread(image_path)
        if img is None:
            raise ValueError("Could not load image.")
        
        resized_img = cv2.resize(img, (150, 150))
        array_img = img_to_array(resized_img) / 255.0
        array_img = np.expand_dims(array_img, axis=0)

        prediction = model.predict(array_img)
        predicted_class = np.argmax(prediction[0])
        label = class_labels[predicted_class]

        # Draw red rectangle and label at top-left
        output_img = cv2.resize(img, (400, 400))
        cv2.rectangle(output_img, (30, 30), (370, 370), (0, 0, 255), 2)
        cv2.putText(output_img, label, (35, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

        result_path = os.path.join("static/results", os.path.basename(image_path))
        cv2.imwrite(result_path, output_img)
        return result_path, label
    except Exception as e:
        raise ValueError("Failed to detect waste.") from e
