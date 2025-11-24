from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from .models import Todo
from django.utils import timezone


def home(request):
    todos = Todo.objects.order_by('-created_at')
    return render(request, 'home.html', {'todos': todos})


def create_todo(request):
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()
        due_date = request.POST.get('due_date') or None
        if due_date:
            try:
                due_date = timezone.datetime.fromisoformat(due_date)
            except Exception:
                due_date = None
        if title:
            Todo.objects.create(title=title, description=description, due_date=due_date)
    return redirect(reverse('todos:home'))


def edit_todo(request, pk):
    todo = get_object_or_404(Todo, pk=pk)
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()
        due_date = request.POST.get('due_date') or None
        if due_date:
            try:
                due_date = timezone.datetime.fromisoformat(due_date)
            except Exception:
                due_date = None
        todo.title = title or todo.title
        todo.description = description
        todo.due_date = due_date
        todo.save()
        return redirect(reverse('todos:home'))
    return render(request, 'home.html', {'todos': [todo], 'edit': todo})


def delete_todo(request, pk):
    todo = get_object_or_404(Todo, pk=pk)
    todo.delete()
    return redirect(reverse('todos:home'))


def toggle_resolved(request, pk):
    todo = get_object_or_404(Todo, pk=pk)
    todo.resolved = not todo.resolved
    todo.save()
    return redirect(reverse('todos:home'))
