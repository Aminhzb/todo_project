
from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from tasks.views import TaskViewSet

# ایجاد روتر برای مدیریت خودکار URLهای ViewSet
router = DefaultRouter()
router.register(r'tasks', TaskViewSet, basename='task')

urlpatterns = [
    path('admin/', admin.site.urls),
    # اضافه کردن مسیرهای DRF/tasks
    path('api/', include(router.urls)),
]
