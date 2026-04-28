from django.urls import path
from . import views

urlpatterns = [
    # add your urls here
    path("", views.index, name="homePage"),
    path("tasks/", views.get_tasks_list, name="tasks"),
    path("tasks/<int:task_id>/", views.get_task_by_id, name="task-by-id"),
    path("tasks/<str:task_name>/", views.get_task_by_name, name="task-by-name"),
    path("time/", views.current_time, name="current-time"),
    path("multiplication/", views.multiplication_table, name="multiplication-table"),

    ]
    
