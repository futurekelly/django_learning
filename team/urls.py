from django.urls import path
# Import views from the current package
from . import views

urlpatterns = [
    path('',views.login,name='login'),
    path('student/',views.student,name='student'),
    path('dashboard/',views.dashboard,name='dashboard'),
]