from django.urls import path
from . import views
urlpatterns = [
    path('', views.cow_list, name='cow_list'),
    path('<int:pk>/', views.cow_detail, name='cow_detail'),
]
