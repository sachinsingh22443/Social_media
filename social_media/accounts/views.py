from django.shortcuts import render, redirect,get_object_or_404
from django.contrib.auth import login
from django.contrib import messages
from django.http import HttpResponse
from .forms import SignupForm, LoginForm



def signupview(request):
    if request.method == "POST":
        form = SignupForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully. Please login.")
            return redirect("login")
    else:
        form = SignupForm()

    return render(request, "accounts/signup.html", {"form": form})


def loginview(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            login(request, form.user)
            return HttpResponse("Login successfully")
    else:
        form = LoginForm()

    return render(request, "accounts/login.html", {"form": form})

from django.contrib.auth.models import User
from .models import Profile
def profiles(request):
    data=User.objects.all()
    return render(request,"accounts/home.html",{'data':data})

# views.py
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.models import User
from .forms import UserUpdateForm, ProfileUpdateForm

def update_profile(request, pk):
    user = get_object_or_404(User, pk=pk)

    user_form = UserUpdateForm(instance=user)
    profile_form = ProfileUpdateForm(instance=user.profile)

    if request.method == "POST":
        user_form = UserUpdateForm(request.POST, instance=user)
        profile_form = ProfileUpdateForm(request.POST, instance=user.profile)

        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            return redirect("profile")  # list page

    return render(request, "accounts/update.html", {
        "user_form": user_form,
        "profile_form": profile_form
    })
