from django.db import models

class Task(models.Model):
    title = models.CharField(max_length=200)
    deadline = models.DateField()

    def __str__(self):
        return f"{self.title} - {self.deadline}"