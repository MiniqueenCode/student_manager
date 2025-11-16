from django.db import models

# Create your models here.


from django.db import models
from django.db.models import JSONField

class Student(models.Model):
    name = models.CharField(max_length=100)
    grades = JSONField(default=list, blank=True)  # لیست نمره‌ها
    average = models.FloatField(default=0)

    def __str__(self):
        return self.name

