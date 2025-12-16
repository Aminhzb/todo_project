from django.shortcuts import render
from rest_framework import viewsets
from .models import Task
from .serializers import TaskSerializer

class TaskViewSet(viewsets.ModelViewSet):
    """
    این ViewSet به‌طور خودکار عملیات زیر را پیاده‌سازی می‌کند:
    - لیست کردن وظایف (GET /api/tasks/)
    - ایجاد وظیفه جدید (POST /api/tasks/)
    - مشاهده جزئیات وظیفه (GET /api/tasks/{id}/)
    - به‌روزرسانی وظیفه (PUT/PATCH /api/tasks/{id}/)
    - حذف وظیفه (DELETE /api/tasks/{id}/)
    """
    queryset = Task.objects.all().order_by('-created_at')
    serializer_class = TaskSerializer
