from django.db import models

class Person(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    created_at = models.DateField(auto_now_add=True)  # เพิ่มบรรทัดนี้