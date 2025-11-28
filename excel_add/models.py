from django.db import models

class Customer(models.Model):
    excel_file = models.FileField(upload_to='excels/')
    