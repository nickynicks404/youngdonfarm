from django.urls import path
from . import views
urlpatterns = [
    path('', views.cow_list, name='livestock_cow_list'),
    path('<int:pk>/', views.cow_detail, name='livestock_cow_detail'),
    path('<int:cow_pk>/milk/', views.add_milk_record, name='add_milk_record'),
    path('milk/', views.milk_dashboard, name='milk_dashboard'),
]
