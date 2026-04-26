from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
#from honeypot.decorators import check_honeypot

from django.http import HttpResponse
from .forms import *


# Create your views here.


def home_view(request):
    return render(request,'home.html')


#@check_honeypot
@login_required
def tasks_view(request):
    
    tasks = Task.objects.filter(user=request.user) # Task.objects.all() will return all the tasks in the database but we only want to return the tasks of the logged in user so we use filter and specify user=request.user
    all_tasks_no= tasks.count()# we are counting the total number of tasks in the database but we can also count the number of tasks of the logged in user by using filter and specifying user=request.user
    task_form=TaskForm() 
    a_text='task(s)'
    if request.method == 'POST':
        task_form = TaskForm(request.POST)
        
        if task_form.is_valid():
            
            task_form.instance.user = request.user
            all_tasks_no=Task.objects.count()
            task_form.save()
            return redirect('home-tasks')

    

    context = {'tasks':tasks,'all_tasks_no':all_tasks_no,'a_text':a_text}
    return render(request,'home_tasks.html',context)

@login_required
def completed_tasks(request):
    completed_tasks = Task.objects.filter(user=request.user, complete=True)
    completed_tasks_no=completed_tasks.count()
    c_text='complete'
    return render(request,'home_tasks.html',{'completed_tasks':completed_tasks, 'completed_tasks_no':completed_tasks_no,'c_text':c_text})

@login_required
def incomplete_tasks(request):#reserved for only getting contents of logged in user's webpage
    incomplete_tasks = Task.objects.filter(user=request.user, complete=False)
    incomplete_tasks_no = incomplete_tasks.count()
    i_text='incomplete'
    return render(request,'home_tasks.html',{'incomplete_tasks':incomplete_tasks,'incomplete_tasks_no':incomplete_tasks_no,'i_text':i_text})

@login_required
def delete_completed_tasks(request):
    del_completed_tasks = Task.objects.filter(user=request.user, complete=True)
    if request.method=='POST':
        del_completed_tasks.delete()
        return redirect('home-tasks')

    return render(request,'crud/delete_completed_tasks.html',{'del_completed_tasks':del_completed_tasks})
    
@login_required
def task_edit_view(request, pk): 
    task_defn = Task.objects.all()
    task = get_object_or_404(Task, user=request.user, id=pk)

    if request.method == "POST":
        form = TaskUpdateForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('home-tasks')

    form = TaskUpdateForm(instance=task)
    return render(request, "crud/task_update_view.html", {"update_form": form, 'task_defn':task_defn})


@login_required
def task_delete_view(request, pk):
    task = get_object_or_404(Task, user=request.user, id=pk)

    if request.method == "POST":
        task.delete()

        # 👇 This tells HTMX to remove the element
        return HttpResponse("")

    return render(request, 'crud/task_confirm_delete.html')
