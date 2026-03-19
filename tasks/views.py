from django.shortcuts import render, redirect, get_object_or_404
from .models import Task

def index(request):
    tasks = Task.objects.all().order_by('deadline')
    return render(request, 'tasks/index.html', {'tasks': tasks})

def add_task(request):
    if request.method == "POST":
        title = request.POST['title']
        deadline = request.POST['deadline']
        Task.objects.create(title=title, deadline=deadline)
    return redirect('index')

def edit_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    if request.method == "POST":
        task.title = request.POST['title']
        task.deadline = request.POST['deadline']
        task.save()
        return redirect('index')
    return render(request, 'tasks/edit.html', {'task': task})

def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.delete()
    return redirect('index')