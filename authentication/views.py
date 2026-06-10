from django.shortcuts import render, redirect, get_list_or_404
from django.contrib import auth, messages
from django.contrib.auth.models import User
from . models import UserProfile


# Create your views here.

def login_user(request):
    if request.method == "POST":
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')

        user = auth.authenticate(username=username, password=password)
        if user is not None:
            auth.login(request, user)

        try:
             profile = UserProfile.objects.get(user=user)

        except UserProfile.DoesNotExist:
            messages.error(request, "Userprofile does not exist")
            return redirect('landing')
        
        if profile.role == 'collector':
            return redirect('collector_dashboard')
        elif profile.role == 'user':
            return redirect('user_dashboard')
        else:
            messages.error(request, "you don't have profile")

    else:
         messages.error(request, "oops something is went wrong")
         return render(request, 'authentication/login.html')
    
    return render(request, "authentication/login.html")


def register(request):
    if request.method == "POST":
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '')
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')

        if password != confirm_password:
            messages.error(request, "your password does not match")
            return redirect('register')
        
        if User.objects.filter(username=username).exists():
            messages.error(request, 'username already exist')
            return redirect('register')
        
        if email and User.objects.filter(email=email).exists():
            messages.error(request, 'email already exist')
            return redirect('register')
        
        user = User.objects.create_user(username=username, password=password, first_name=first_name, last_name=last_name)
        messages.success(request, f"{username} created successfully")
        return redirect('login')
        

    return render(request, 'authentication/register.html')


def logout(request):
    auth.logout(request)
    return redirect('landing')

        
