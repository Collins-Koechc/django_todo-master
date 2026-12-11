from django.shortcuts import render, redirect,get_object_or_404
# Create your views here.
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .models import Task
from .forms import TaskForms


@login_required
def task_list(request):

    tasks =Task.objects.filter(user=request.user)

    if request.method == 'POST':
        form = TaskForms(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            return redirect('task_list')
    else:
        form = TaskForms()        
    context = {
        'tasks': tasks,'form': form
    }

    return render(request, 'tasks/task_list.html', context)


@login_required    
def toggle_task(request, pk):
    task =get_object_or_404(Task, pk=pk, user=request.user)
    task.completed = not task.completed
    task.save()
    return redirect('task_list')
@login_required
def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    task.delete()
    return redirect('task_list')    



def signup_view(request):
    if request.method =='POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('task_list')
    else:
        form = UserCreationForm()        
    return render(request, 'tasks/signup.html', {'form': form})    