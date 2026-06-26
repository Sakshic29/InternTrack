from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('applications/', views.application_list, name='list'),
    path('applications/add/', views.add_application, name='add'),
    path('applications/edit/<int:pk>/', views.edit_application, name='edit'),
    path('applications/delete/<int:pk>/', views.delete_application, name='delete'),
]