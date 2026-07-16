from django.contrib.auth import views as auth_views
from django.urls import path

from . import views


urlpatterns = [
    path('', views.home, name='home'),
    path('signup/', views.signup, name='signup'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('login/', auth_views.LoginView.as_view(template_name='core/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('register/donor/', views.donor_register, name='donor_register'),
    path('register/patient/', views.patient_register, name='patient_register'),
    path('donor/profile/', views.donor_profile, name='donor_profile'),
    path('donor/history/', views.donor_history, name='donor_history'),
    path('donors/search/', views.donor_search, name='donor_search'),
    path('blood/request/', views.request_blood, name='request_blood'),
    path('blood/my-requests/', views.my_requests, name='my_requests'),
    path('admin-panel/stock/', views.manage_stock, name='manage_stock'),
    path('admin-panel/requests/', views.manage_requests, name='manage_requests'),
    path('admin-panel/requests/<int:pk>/<str:status>/', views.update_request_status, name='update_request_status'),
    path('admin-panel/donations/', views.record_donation, name='record_donation'),
]
