from django.urls import path
from . import views
urlpatterns = [
    path('', views.inventory_list, name='inventory_list'),
    path('<int:item_pk>/movement/', views.stock_movement, name='stock_movement'),
]
