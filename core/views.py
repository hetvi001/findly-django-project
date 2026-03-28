from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login

from core.models import FoundItem, LostItem

def home(request):
    return render(request, 'core/home.html')



def login_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('dashboard')   # Important
        else:
            return render(request, 'login.html', {'error': 'Invalid username or password'})

    return render(request, 'login.html')


def  signup_view(request):

    if request.method == "POST":
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            return render(request, 'signup.html', {'error': 'Username already exists'})

        user = User.objects.create_user(username=username, email=email, password=password)

    
        return redirect('login')
    
    return render(request, 'signup.html')

def report_lost(request):
    if request.method == "POST":
        item_name = request.POST["item_name"]
        description = request.POST["description"]
        location = request.POST["location"]
        date = request.POST["date"]

        LostItem.objects.create(
            user=request.user,
            item_name=item_name,
            description=description,
            location=location,
            date=date
        )

        return redirect("dashboard")

    return render(request, "report_lost.html")

def report_found(request):
    if request.method == "POST":
        item_name = request.POST["item_name"]
        description = request.POST["description"]
        location = request.POST["location"]
        date = request.POST["date"]

        FoundItem.objects.create(
            user=request.user,
            item_name=item_name,
            description=description,
            location=location,
            date=date
        )

        return redirect("dashboard")

    return render(request, "report_found.html")



def dashboard(request):
    lost_items = LostItem.objects.filter(user=request.user)
    found_items = FoundItem.objects.filter(user=request.user)

    return render(request, 'dashboard.html', {
        'lost_items': lost_items,
        'found_items': found_items
    })



