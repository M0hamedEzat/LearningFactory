from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('students/', views.students, name='students'),
    path('about/', views.about, name='about'),
    path('equipment/', views.equipment, name='equipment'),
    path('login/', views.auc_login, name='login'),
    path('verify/<uidb64>/<token>/', views.verify_auc_email, name='verify_auc_email'),
    path('logout/', views.auc_logout, name='logout'),
]