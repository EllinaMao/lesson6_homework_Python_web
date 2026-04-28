from django.http import JsonResponse
from .models import Tasks as Task, tasks
from django.http import HttpRequest, HttpResponse
from http import HTTPStatus
from .utils import get_current_timestamp, get_readable_timestamp
from .serializers import TaskSerializer

# Create your views here.

def index(request: HttpRequest) -> HttpResponse:
    return JsonResponse(
        {
            "message": "welcome to homework 6",
            "tasks": 
            {
                "task1":{
                    "description": "1) Вивести на сторінку точний час та дату",
                    "path": "/time/"
                },
                "task2":{
                    "description": "2) Вивести таблицю множення від 1 до 10",
                    "path": "/multiplication/?start=<start>&end=<end>",
                    "query_params": {
                        "start": "початкове число (за замовчуванням 1)",
                        "end": "кінцеве число (за замовчуванням 10)"
                    }
                },
                "task3" : {
                    "description": '''3) Вивести список задач:
-використовуйте динамічні URL
 - отримати задачу по айді
 - отримати задачу по назві''',
                    "path": {
                        "get all tasks": "/tasks/",
                        "get task by id": "/tasks/<int:task_id>/",
                        "get task by name": "/tasks/<str:task_name>/"
                    }
                }
            }
            
        }, 
        status=HTTPStatus.OK, 
        json_dumps_params={"indent": 4, "ensure_ascii": False}, 
        content_type="application/json; charset=utf-8", 
        safe=False
    )

def current_time(request: HttpRequest) -> JsonResponse:
    '''возвращает текущую дату и время'''
    current_timestamp = get_current_timestamp()
    readable_time = get_readable_timestamp(current_timestamp)
    return JsonResponse({"current_time": readable_time}, status=HTTPStatus.OK, json_dumps_params={"indent": 4, "ensure_ascii": False}, content_type="application/json; charset=utf-8", safe=False)

def multiplication_table(request: HttpRequest, start:int = 1, end:int = 10) -> JsonResponse:
    '''возвращает таблицу умножения от start до end'''
    table = {}
    for i in range(start, end + 1):
        table[i] = {j: i * j for j in range(start, end + 1)}
    return JsonResponse(table, status=HTTPStatus.OK, json_dumps_params={"indent": 4, "ensure_ascii": False}, content_type="application/json; charset=utf-8", safe=False)
  
def get_tasks_list(request: HttpRequest) -> JsonResponse:
    '''возвращает список всех задач'''
    if not tasks or len(tasks) < 1:
        return JsonResponse({"message": "No tasks found"}, status=HTTPStatus.OK, json_dumps_params={"indent": 4, "ensure_ascii": False}, content_type="application/json; charset=utf-8", encoder = TaskSerializer) 
    
    return JsonResponse(tasks, status=HTTPStatus.OK, json_dumps_params={"indent": 4, "ensure_ascii": False}, content_type="application/json; charset=utf-8", encoder = TaskSerializer, safe=False)


def get_task_by_id(request: HttpRequest, task_id: int) -> JsonResponse:
    '''возвращает задачу по id'''
    task = next((task for task in tasks if task.id == task_id), None)
    if task is None:
        return JsonResponse({"message": f"Task with id {task_id} not found"}, status=HTTPStatus.NOT_FOUND, json_dumps_params={"indent": 4, "ensure_ascii": False}, content_type="application/json; charset=utf-8", encoder = TaskSerializer)
    
    return JsonResponse(task.__dict__, status=HTTPStatus.OK, json_dumps_params={"indent": 4, "ensure_ascii": False}, content_type="application/json; charset=utf-8", encoder = TaskSerializer, safe=False)
    

def get_task_by_name(request: HttpRequest, task_name: str) -> JsonResponse:
    '''возвращает задачу по имени'''
    task = next((task for task in tasks if task.name == task_name), None)
    if task is None:
        return JsonResponse({"message": f"Task with name '{task_name}' not found"}, status=HTTPStatus.NOT_FOUND, json_dumps_params={"indent": 4, "ensure_ascii": False}, content_type="application/json; charset=utf-8", encoder = TaskSerializer)
    
    return JsonResponse(task.__dict__, status=HTTPStatus.OK, json_dumps_params={"indent": 4, "ensure_ascii": False}, content_type="application/json; charset=utf-8", encoder = TaskSerializer, safe=False)

