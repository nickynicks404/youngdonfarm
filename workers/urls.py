from django.urls import path
from . import views
urlpatterns = [
    path('', views.worker_list, name='worker_list'),
    path('<int:pk>/', views.worker_detail, name='worker_detail'),
    path('attendance/', views.mark_attendance, name='mark_attendance'),
]
