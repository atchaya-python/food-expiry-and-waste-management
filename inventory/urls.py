
from django.urls import path
from . import views

urlpatterns = [
    path('', views.food_list, name='food_list'),
    path('add/', views.add_food, name='add_food'),
    path('update/<int:id>/', views.update_food, name='update_food'),
    path('delete/<int:id>/', views.delete_food, name='delete_food'),
    path('expiry-alert/', views.expiry_alert, name='expiry_alert'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('low-stock/', views.low_stock_alert, name='low_stock_alert'),

    # Download Food Inventory Report
    path('export/', views.export_food_csv, name='export_food_csv'),
]
