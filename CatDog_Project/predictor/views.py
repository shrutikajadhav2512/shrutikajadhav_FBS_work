from django.shortcuts import render
import numpy as np
from PIL import Image
import io

_model = None

def get_model():
    global _model
    if _model is None:
        from tensorflow.keras.applications import MobileNetV2
        from tensorflow.keras.applications.mobilenet_v2 import preprocess_input
        _model = MobileNetV2(weights='imagenet')
    return _model

def home(request):
    result = None
    confidence = None
    image_url = None

    if request.method == 'POST' and request.FILES.get('image'):
        uploaded = request.FILES['image']
        img = Image.open(uploaded).convert('RGB')
        img = img.resize((224, 224))
        arr = np.array(img)
        arr = np.expand_dims(arr, axis=0)

        from tensorflow.keras.applications.mobilenet_v2 import preprocess_input
        arr = preprocess_input(arr)

        model = get_model()
        preds = model.predict(arr)
        top_class = int(np.argmax(preds[0]))
        conf = float(np.max(preds[0]) * 100)

        # ImageNet IDs: Dogs 151-268, Cats 281-285
        if 151 <= top_class <= 268:
            result = "Dog"
        elif 281 <= top_class <= 285:
            result = "Cat"
        else:
            result = "Not a Cat or Dog"

        confidence = round(conf, 2)

    return render(request, 'home.html', {'result': result, 'confidence': confidence})