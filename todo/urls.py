from django.urls import path
from .views import *
from . import views

urlpatterns = [
    path('', ListListView.as_view(), name='list-list'),
    path('list/add/', ListCreateView.as_view(), name='list-create'),
    path('list/<int:pk>/delete/', views.ListDeleteView.as_view(), name='list-delete'),

    path('tasks/<int:list_id>/', TaskListView.as_view(), name='task-list'),
    path('tasks/<int:list_id>/add/', TaskCreateView.as_view(), name='task-create'),
    path('task/delete/<int:pk>/', TaskDeleteView.as_view(), name='task-delete'),
]

