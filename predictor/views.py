import sys
try:
    import numpy._core.numeric as _num
    sys.modules['numpy.core.numeric'] = _num
except Exception:
    pass
import pickle
import os
from django.shortcuts import render

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(os.path.join(BASE_DIR, 'Student_model.pkl'), 'rb') as f:
    model = pickle.load(f)

def home(request):
    result = None
    if request.method == 'POST':
        gender = 1 if request.POST.get('gender') == 'Male' else 0
        study_hours = float(request.POST.get('study_hours'))
        attendance = float(request.POST.get('attendance'))
        sleep_hours = float(request.POST.get('sleep_hours'))
        prev_score = float(request.POST.get('prev_score'))
        assignments = float(request.POST.get('assignments'))
        tuition = 1 if request.POST.get('tuition') == 'Yes' else 0

        data = [[gender, study_hours, attendance, sleep_hours, prev_score, assignments, tuition]]
        pred = model.predict(data)[0]

        if pred == 1:
            result = "PASS ✅ - Congratulations!"
        else:
            result = "FAIL ❌ "

    return render(request, 'home.html', {'result': result})
