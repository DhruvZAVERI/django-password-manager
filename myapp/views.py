#views.py
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required


from django.shortcuts import render
import json
import random
import string


import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def generate_password():
    chars = string.ascii_letters + string.digits + string.punctuation
    password = ""
    length = 12

    for i in range(length):
        password += random.choice(chars)

    return password 

def load(FILE):
    if not os.path.exists(FILE):
        with open(FILE, "w") as f:
            json.dump({}, f)   

    with open(FILE, "r") as f:
        return json.load(f)

def save(FILE,data):
    with open(FILE,"w") as f:
        json.dump(data,f,indent=4)
    
@login_required
def home(request):
    FILE = os.path.join(BASE_DIR, f"{request.user.username}_password.json")
    message = ""
    results_list = [] 

    if request.method == "POST":
        action = request.POST.get("action")
        data = load(FILE)

        if action == "save":
            platform = request.POST.get("platform").strip().lower()
            username = request.POST.get("username").strip()
            email = request.POST.get("email").strip()

            if not platform or not username or not email:
                message = "All fields are required"
            else:
                password = generate_password()
                
                if platform in data:
                    message = "Platform already exists!"
                
                data[platform] = {
                    "platform": platform,
                    "username": username,
                    "email": email,
                    "password": password
                }
                save(FILE,data)
                
                results_list = [data[platform]] 
                message = f"Saved Successfully! Password: {password}"

        elif action == "search":
            search = request.POST.get("search").strip().lower()
            if search in data:
                results_list = [data[search]]
            else:
                message = "No data found for this platform"


    return render(request, "home.html", {
        "message": message,
        "results": results_list 
    })


def user_signup(request):
    message = ""
    print("VIEW HIT",request.method)
    if request.method == "POST":
        print("POST RECEIVED")
        username = request.POST.get("username","").strip()
        password = request.POST.get("password","").strip()
        email = request.POST.get("email","").strip()

        print("SIGNUP DATA:",username,password,email)

        if not username or not password:
            message = "All fields are requird"

        elif User.objects.filter(username=username).exists():
            message = "User already exists"

        else:
            user = User.objects.create_user(
                username=username,
                password=password,
                email=email
            )
            print("USER CREATED:",user)
            return redirect("/login/")
    print("USER COUNT: ", User.objects.count())
    return render(request,"signup.html",{"message":message})



def user_login(request):
    message = ""

    if request.method == "POST":
        username = request.POST.get("username","").strip()
        password = request.POST.get("password","").strip()

        user = authenticate(request,username=username,password=password)

        if user is not None:
            login(request, user)
            return redirect("/home/")
        else:
            message = "invalid creadentials"

    return render(request, "login.html",{"message":message})

def user_logout(request):
    logout(request)
    return redirect("/login/")
