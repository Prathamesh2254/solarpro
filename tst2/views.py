from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import Customer,Enquiery


# =========================
# HOME
# =========================

def index(request):
    return render(request, "home.html")


def home(request):
    return render(request, "home.html")


# =========================
# SERVICES
# =========================

def services(request):
    return render(request, "services.html")


# =========================
# ABOUT
# =========================

def about(request):
    return render(request, "about.html")


# =========================
# PROJECTS
# =========================

def projects(request):
    return render(request, "projects.html")


# =========================
# CONTACT
# =========================

def contact(request):
    if request.method == "POST":

        First_Name = request.POST.get("first_name")
        Last_Name = request.POST.get("last_name")
        Phone_Number = request.POST.get("phone")
        Service_Required = request.POST.get("service")
        Email = request.POST.get("email")
        Messages = request.POST.get("message")


        enquiery = Enquiery(
                First_Name = First_Name,
                Last_Name = Last_Name,
                Phone_Number = Phone_Number,
                Service_Required = Service_Required,
                Email = Email,
                Messages = Messages ,
                )
        enquiery.save()
         # Success
        messages.success(request,"Sent successfully !")
        return redirect("contact")

    return render(request, "contact.html")


# =========================
# REGISTER
# =========================

def register(request):

    if request.method == "POST":

        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        # Check required fields
        if not username or not email or not password:
            messages.error(
                request,
                "Please fill in all required fields."
            )
            return render(request, "accounts/register.html")

       # Check passwords
        if password != confirm_password:
            messages.error(
                request,
                "Passwords do not match."
            )
            return render(request, "accounts/register.html")

        # Check username already exists
        if Customer.objects.filter(username=username).exists():
            messages.error(
                request,
                "Username already exists."
            )
            return render(request, "accounts/register.html")

        # Check email already exists
        if Customer.objects.filter(email=email).exists():
            messages.error(
                request,
                "Email is already registered."
            )
            return render(request, "accounts/register.html")

        # Create user
        user = Customer.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        # Success
        messages.success(
            request,
            "Registration successful!"
        )

        return redirect("login")

    return render(request, "accounts/register.html")


# =========================
# LOGIN
# =========================

def login_view(request):

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request,username=username,password=password)
        if user is not None:
            login(request, user)
            return redirect("home")
        messages.error(
            request,
            "Invalid username or password."
        )

    return render(request, "accounts/login.html")


# =========================
# LOGOUT
# =========================

def logout_view(request):

    logout(request)

    messages.success(
        request,
        "You have been logged out."
    )

    return redirect("home")


# =========================
# PROFILE
# =========================

def profile(request):

    return render(
        request,
        "customer/profile.html"
    )


# =========================
# MY BOOKINGS
# =========================

def my_bookings(request):

    return render(
        request,
        "customer/my_bookings.html"
    )