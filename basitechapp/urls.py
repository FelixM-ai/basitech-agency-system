from django.urls import path
from django.contrib.auth import views as auth_views

from .import views 
(
    views.dashboard,
    views.client_list, views.client_create, views.client_update, views.client_delete,
    views.project_list, views.project_create, views.project_update, views.project_delete, 
    views.campaign_list, views.campaign_create, views.campaign_update, views.campaign_delete
)

urlpatterns = [
    path('', views.home, name='home'),  # public homepage
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(
        template_name='registration/login.html'
    ), name='login'),
    path('logout/',views.logout_user,name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    # Clients
    path('clients/', views.client_list, name='client_list'),
    path('clients/add/', views.client_create, name='client_create'),
    path('clients/edit/<int:pk>/', views.client_update, name='client_update'),
    path('clients/delete/<int:pk>/', views.client_delete, name='client_delete'),

    # Projects
    path('projects/', views.project_list, name='project_list'),
    path('projects/add/', views.project_create, name='project_create'),
    path('projects/edit/<int:pk>/', views.project_update, name='project_update'),
    path('projects/delete/<int:pk>/', views.project_delete, name='project_delete'),

    
    path('campaigns/', views.campaign_list, name='campaign_list'),
    path('campaigns/add/', views.campaign_create, name='campaign_create'),
    path('campaigns/edit/<int:pk>/', views.campaign_update, name='campaign_update'),
    path('campaigns/delete/<int:pk>/', views.campaign_delete, name='campaign_delete'),
]