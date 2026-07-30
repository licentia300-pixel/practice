from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib import messages,auth

# Create your views here.
def register(request):
    if request.method == 'POST':
        first_name = request.POST['first_name']
        last_name = request.POST['last_name']
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        password2 = request.POST['password2']

        if password == password2:
            if User.objects.filter(username=username).exists():
                messages.error(request, 'Username already exists')
                return render(request,'accounts/register.html')
            else:
                if User.objects.filter(email=email.lower()).exists():
                    messages.error(request, 'Email already exists')
                    return render(request,'accounts/register.html')
                else:
                    user = User.objects.create_user(
                        username=username, password=password, email=email.lower(), first_name=first_name, last_name=last_name
                        )
                    user.save()
                    messages.success(request, 'You are now registered and can log in')
                    return redirect('accounts:login')
        else:
            messages.error(request, 'Passwords do not match')
            return render(request,'accounts/register.html')
    else:
        return render(request,'accounts/register.html')

def login(request):
    return render(request,'accounts/login.html')

def logout(request):
    return render(request,'accounts/logout.html')

def dashboard(request):
    return render(request,'accounts/dashboard.html')