from django.urls import path
from . import views


urlpatterns = [
    path("todos", views.todo_list, name="todos"),
    path("todo/<slug:slug>", views.todo_detail, name="todo"),
    path("todo_create/", views.todo_post, name="create"),
    path("todo_update/<slug:slug>/", views.update_todo, name="update"),
    path("todo_delete/<slug:slug>", views.delete_todo, name="delete"),
    path("pending", views.pending_task, name="pending"),
    path("progress", views.progress_task, name="progress"),
    path("complete", views.complete_task, name="complete"),
    path("search", views.search_task, name="search"),
]
