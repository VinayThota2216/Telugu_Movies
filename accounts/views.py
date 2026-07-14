from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required

from .forms import RegisterForm, LoginForm


# Intro Screen
@login_required
def intro_view(request):
    return render(request, "intro.html")


# Register
def register_view(request):

    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Registration successful. Please login.")
            return redirect("login")

        messages.error(request, "Please correct the errors below.")

    else:
        form = RegisterForm()

    return render(request, "register.html", {"form": form})


# Login
def login_view(request):

    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":

        form = LoginForm(request, data=request.POST)

        if form.is_valid():

            user = form.get_user()
            login(request, user)

            # Remember Me
            if request.POST.get("remember_me"):
                request.session.set_expiry(60 * 60 * 24 * 30)   # 30 Days
            else:
                request.session.set_expiry(0)                   # Browser Session

            messages.success(request, f"Welcome, {user.username}!")

            # Redirect to Intro Animation
            return redirect("intro")

        messages.error(request, "Invalid username or password.")

    else:
        form = LoginForm()

    return render(request, "login.html", {"form": form})


# Logout
@login_required
def logout_view(request):

    logout(request)
    request.session.flush()

    messages.success(request, "You have been logged out successfully.")

    return redirect("login")


# Profile
@login_required
def profile_view(request):
    return render(request, "profile.html")