from django.urls import path
from django.contrib.auth import views as auth_views
from .import views

urlpatterns =[
    path('', views.task_list, name='task_list'), 
    path('toggle/<int:pk>/', views.toggle_task, name='toggle_task'),
    path('delete/<int:pk>/', views.delete_task, name='delete_task'),    
    
    #Authentication URLs
    path('signup/', views.signup_view, name='signup'),

    path('login/', auth_views.LoginView.as_view(template_name='tasks/login.html'), name='login'),
    path('logout/',auth_views.LogoutView.as_view(), name='logout'),

]
