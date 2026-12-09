from django.shortcuts import render, redirect,get_object_or_404
# Create your views here.
from .models import Task
from .forms import TaskForms

def task_list(request):
    tasks =Task.objects.all()

    if request.method == 'POST':
        form = TaskForms(request.POST)
        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form = TaskForms()        
    context = {
        'tasks': tasks,'form': form
    }

    return render(request, 'tasks/task_list.html', context)
def toggle_task(request, pk):
    task =get_object_or_404(Task, pk=pk)
    task.completed = not task.completed
    task.save()
    return redirect('task_list')

def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.delete()
    return redirect('task_list')    
