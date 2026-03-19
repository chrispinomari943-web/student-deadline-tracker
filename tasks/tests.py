from django.test import TestCase
from .models import Task

class TaskModelTest(TestCase):
    def test_task_creation(self):
        task = Task.objects.create(title="Test Task", deadline="2026-03-18")
        self.assertEqual(task.title, "Test Task")
        self.assertEqual(str(task), "Test Task - 2026-03-18")
