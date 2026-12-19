from django.shortcuts import render
import tensorflow as tf
import numpy as np
from keras.utils import img_to_array
from PIL import Image
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, 'cat_dog_model.h5')
model = tf.keras.models.load_model(MODEL_PATH)

def predict(request):
    if request.method == 'POST' and request.FILES.get('image'):
        img_file = request.FILES['image']
        img = Image.open(img_file).convert('RGB')
        img = img.resize((64,64))
        img = img_to_array(img) / 255.0
        img = np.expand_dims(img, axis=0)
        result = model.predict(img)[0][0]
        answer = "Dog 🐶" if result >= 0.5 else "Cat 🐱"
        return render(request, 'result.html', {'answer': answer})
    return render(request, 'index.html')