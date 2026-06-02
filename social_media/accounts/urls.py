from django.urls import path
from .views import signupview,loginview,profiles,update_profile

urlpatterns = [
    path("",signupview,name='signup'),
    path("login/",loginview,name='login'),
    path("profile/",profiles,name='profile'),
    path("update/<int:pk>/",update_profile,name='update')
]
