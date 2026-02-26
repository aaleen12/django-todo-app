from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
from .forms import TaskForm


def task_list(request):
    sort = request.GET.get('sort')

    if sort == 'completed':
        tasks = Task.objects.all().order_by('-completed')
    elif sort == 'date':
        tasks = Task.objects.all().order_by('-due_date')
    else:
        tasks = Task.objects.all().order_by('-created_date')

    return render(request, 'tasks/task_list.html', {'tasks': tasks})


def add_task(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form = TaskForm()
    return render(request, 'tasks/add_task.html', {'form': form})


def complete_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.completed = True
    task.save()
    return redirect('task_list')


def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.delete()
    return redirect('task_list')


def submit_tasks(request):
    Task.objects.filter(completed=False).update(submitted=True)
    return redirect('task_list')