from django.urls import path
# Import views from the current package
from . import views

urlpatterns = [
   
    path('',views.student,name='student'),
    path('login/',views.login,name='login'),
    path('dashboard/',views.dashboard,name='dashboard'),
]