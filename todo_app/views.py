from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view, permission_classes
from .models import Todo, GroupTask
from .serializers import TodoSerializer
from .pagination import TodoPagination
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Q
from django.core.paginator import Paginator


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def todo_list(request):
    user = request.user
    todos = Todo.objects.filter(user=user)
    paginator = TodoPagination()
    paginated_todos = paginator.paginate_queryset(todos, request)

    serializer = TodoSerializer(paginated_todos, many=True)
    # return Response(serializer.data, status=status.HTTP_200_OK)
    return paginator.get_paginated_response(serializer.data)


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def todo_detail(request, slug):
    user = request.user
    todo = get_object_or_404(Todo, slug=slug, user=user)
    serializer = TodoSerializer(todo)

    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def todo_post(request):
    title = request.data.get("title")
    description = request.data.get("description")
    group_name = request.data.get("group_name")
    status = request.data.get("status")
    start_date = request.data.get("start_date")
    end_date = request.data.get("end_date")

    task_group = get_object_or_404(GroupTask, name=group_name)
    user = request.user

    todo = Todo.objects.create(
        title=title,
        user=user,
        description=description,
        group=task_group,
        status=status,
        start_date=start_date,
        end_date=end_date,
    )
    serializer = TodoSerializer(todo)
    return Response(serializer.data)


@api_view(["PUT"])
@permission_classes([IsAuthenticated])
def update_todo(request, slug):
    title = request.data.get("title")
    description = request.data.get("description")
    group_name = request.data.get("group_name")
    status = request.data.get("status")
    start_date = request.data.get("start_date")
    end_date = request.data.get("end_date")

    task_group = get_object_or_404(GroupTask, name=group_name)
    user = request.user

    todo = Todo.objects.get(slug=slug)

    todo.title = title
    todo.description = description
    todo.group = task_group
    todo.status = status
    todo.user = user
    todo.start_date = start_date
    todo.end_date = end_date

    todo.save()

    serializer = TodoSerializer(todo)
    return Response(serializer.data)


@api_view(["DELETE"])
@permission_classes([IsAuthenticated])
def delete_todo(request, slug):
    user = request.user
    todo = get_object_or_404(Todo, slug=slug, user=user)
    todo.delete()

    return Response(
        {"Message": "Todo deleted successfully"}, status=status.HTTP_204_NO_CONTENT
    )


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def pending_task(request):
    user = request.user
    pending = Todo.objects.filter(status="Pending", user=user)
    paginator = TodoPagination()
    paginated_pending = paginator.paginate_queryset(pending, request)
    serializer = TodoSerializer(paginated_pending, many=True)
    # return Response(serializer.data)
    return paginator.get_paginated_response(serializer.data)


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def progress_task(request):
    user = request.user
    progress = Todo.objects.filter(status="Progress", user=user)
    paginator = TodoPagination()
    progress_paginated = paginator.paginate_queryset(progress, request)
    serializer = TodoSerializer(progress_paginated, many=True)
    # return Response(serializer.data)
    return paginator.get_paginated_response(serializer.data)


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def complete_task(request):
    user = request.user
    completed = Todo.objects.filter(status="Completed", user=user)
    paginator = TodoPagination()
    completed_paginated = paginator.paginate_queryset(completed, request)
    serializer = TodoSerializer(completed_paginated, many=True)
    # return Response(serializer.data)
    return paginator.get_paginated_response(serializer.data)


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def search_task(request):
    query = request.query_params.get("search") or request.data.get("search")
    user = request.user
    if not query:
        return Response("No query provided", status=400)

    task = Todo.objects.filter(user=user).filter(
        Q(title__icontains=query)
        | Q(description__icontains=query)
        | Q(status__icontains=query)
    )
    paginator = TodoPagination()
    search_paginated = paginator.paginate_queryset(task, request)
    serializer = TodoSerializer(search_paginated, many=True)
    # return Response(serializer.data)
    return paginator.get_paginated_response(serializer.data)
