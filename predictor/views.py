import sys
import numpy as np
try:
    import numpy._core as _core
    sys.modules['numpy.core'] = _core
    sys.modules['numpy.core.numeric'] = _core.numeric
    sys.modules['numpy.core.multiarray'] = _core.multiarray
    sys.modules['numpy.core.umath'] = _core.umath
    sys.modules['numpy.core._multiarray_umath'] = _core._multiarray_umath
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
