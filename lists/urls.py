from . import views
from django.urls import path

urlpatterns = [
    path('', views.indexView, name='index'), 
    path('api/todos/', views.todoListApiView, name='todo-list-api'),
    path('api/todos/<str:pk>/', views.todoListApiUidView, name='todo-detail-api'),
]
