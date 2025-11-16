from .database import session, Student
import json
from django.http import JsonResponse
from .models import Student
from django.shortcuts import render, get_object_or_404, redirect
from .forms import StudentForm
# students/views.py

def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    return render(request, 'students/student_detail.html', {'student': student})

# لیست دانش‌آموزان
def student_list(request):
    students = Student.objects.all()
    return render(request, 'students/student_list.html', {'students': students})

# افزودن دانش‌آموز
def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            # اگر فرم خودش grades را پاکسازی کرده (list)، از آن استفاده کن
            grades_field = form.cleaned_data.get('grades', None)
            if isinstance(grades_field, (list, tuple)):
                grades = [float(x) for x in grades_field]
            else:
                # ممکن است رشته JSON ارسال شده باشد
                grades_raw = request.POST.get('grades', '[]')
                try:
                    grades = json.loads(grades_raw) if isinstance(grades_raw, str) else list(grades_raw)
                except Exception:
                    grades = []

            # رند کردن به دو رقم اعشار (در صورت نیاز)
            grades = [round(float(g), 2) for g in grades]

            student = form.save(commit=False)
            student.grades = grades
            student.average = round(sum(grades)/len(grades), 2) if grades else 0
            student.save()
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'students/student_form.html', {'form': form, 'student': None})

# ویرایش دانش‌آموز
def edit_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            grades_field = form.cleaned_data.get('grades', None)
            if isinstance(grades_field, (list, tuple)):
                grades = [float(x) for x in grades_field]
            else:
                grades_raw = request.POST.get('grades', '[]')
                try:
                    grades = json.loads(grades_raw) if isinstance(grades_raw, str) else list(grades_raw)
                except Exception:
                    grades = []

            grades = [round(float(g), 2) for g in grades]
            student = form.save(commit=False)
            student.grades = grades
            student.average = round(sum(grades)/len(grades), 2) if grades else 0
            student.save()
            return redirect('student_list')
    else:
        form = StudentForm(instance=student)
    return render(request, 'students/student_form.html', {'form': form, 'student': student})


# حذف دانش‌آموز
def delete_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    student.delete()
    return redirect('student_list')




