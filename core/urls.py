from django.urls import path
from . import views

urlpatterns = [
    path('',views.index,name='index'),
    path('login/',views.login,name='login'),
    path('worker_dashboard/',views.worker_dashboard,name='worker_dashboard'),
    path('citizen_dashboard/',views.citizen_dashboard,name='citizen_dashboard'),
    path('admin_dashboard/',views.admin_dashboard,name='admin_dashboard'),
    path('signup/',views.signup,name='signup'),
    path('add_worker/',views.add_worker,name='add_worker'),
    
]
