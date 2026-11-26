from django.urls import path
from . import views

urlpatterns = [
    path('', views.donation_list, name='donation_list'),
    path('add/', views.add_donation, name='add_donation'),
    path('update/<int:id>/', views.update_donation, name='update_donation'),
    path('delete/<int:id>/', views.delete_donation, name='delete_donation'),
    path('mark-donated/<int:id>/', views.mark_donated, name='mark_donated'),

    # Download Donation Report
    path('export/', views.export_donations_csv, name='export_donations_csv'),
]