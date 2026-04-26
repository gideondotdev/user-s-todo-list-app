from django.urls import path
from . import views

urlpatterns = [
    path('',views.home_view,name='home'),
    path('tasks/',views.tasks_view,name='home-tasks'),
    path('edit/todo-list/<int:pk>/',views.task_edit_view,name='update'),
    path('delete/todo-list/<int:pk>/',views.task_delete_view,name='delete'),
    path('todo-list/completed_tasks/',views.completed_tasks,name='completed-tasks'),
    path('todo-list/incomplet_tasks/',views.incomplete_tasks,name='incomplete-tasks'),
    path('todo-list/del_completed_tasks/',views.delete_completed_tasks,name='del-completed-tasks'),
    
]

