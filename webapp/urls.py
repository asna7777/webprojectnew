from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('register/', views.register, name='register'),

    path('login/', views.CustomLoginView.as_view(), name='login'),
    path('logout/', views.logout, name='logout'),

    path('welcome/', views.welcome, name='welcome'),
    path('adminpage/', views.adminpage, name='adminpage'),
]
