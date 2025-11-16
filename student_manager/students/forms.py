# students/forms.py
from django import forms
from .models import Student
import json

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'grades']
        widgets = {
            'grades': forms.HiddenInput(),  # نمرات به صورت hidden ذخیره میشن
        }

    # def clean_grades(self):
    #     data = self.cleaned_data.get('grades', '[]')
    #     try:
    #         grades = json.loads(data)
    #     except json.JSONDecodeError:
    #         raise forms.ValidationError("لیست نمرات نامعتبر است.")
    #
    #     for g in grades:
    #         if not isinstance(g, (int, float)):
    #             raise forms.ValidationError("هر نمره باید عدد باشد.")
    #         if g < 0 or g > 20:
    #             raise forms.ValidationError("هر نمره باید بین 0 تا 20 باشد.")
    #     return grades

def clean_grades(self):
    data = self.cleaned_data.get('grades', '[]')

    # اگر لیست پایتونی بود
    if isinstance(data, list):
        grades = data

    # اگر رشته بود، JSON تبدیلش کن
    elif isinstance(data, str):
        try:
            grades = json.loads(data)
        except json.JSONDecodeError:
            raise forms.ValidationError("لیست نمرات نامعتبر است.")

    else:
        raise forms.ValidationError("فرمت نمرات معتبر نیست.")

    #‌ اعتبارسنجی
    for g in grades:
        try:
            g = float(g)
        except ValueError:
            raise forms.ValidationError("هر نمره باید عدد باشد.")
        if not (0 <= g <= 20):
            raise forms.ValidationError("هر نمره باید بین 0 تا 20 باشد.")

    return grades


