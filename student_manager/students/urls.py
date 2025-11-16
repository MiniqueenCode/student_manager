# students/urls.py
from django.urls import path
from . import views


urlpatterns = [
    path('', views.student_list, name='student_list'),
    path('add/', views.add_student, name='add_student'),
    #path('add-grade/', views.add_grade_ajax, name='add_grade_ajax'),
    path('edit/<int:pk>/', views.edit_student, name='edit_student'),  # <--- اینجا pk به جای student_id
    path('delete/<int:pk>/', views.delete_student, name='delete_student'),  # بعداً برای حذف
    path('detail/<int:pk>/', views.student_detail, name='student_detail'),  # این خط برای جزئیات
]
