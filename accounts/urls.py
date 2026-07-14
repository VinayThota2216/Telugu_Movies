from django.urls import path
from accounts.views import *


urlpatterns = [

    path("", intro_view, name="intro"),
    
    path("intro/",intro_view, name="intro"),

    path("register/", register_view, name="register"),

    path("login/", login_view, name="login"),

    path("logout/", logout_view, name="logout"),

    path("profile/", profile_view, name="profile"),
]