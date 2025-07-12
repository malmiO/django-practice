from . import views
from django.urls import path

urlpatterns = [
    path('', views.reviewListView, name='reviews'),
]
