from django.shortcuts import redirect, render
from .forms import UserRegistrationForm, UserLoginForm
from django.contrib.auth import login, logout

# Create your views here.
def sign_up(request):
    form = UserRegistrationForm()
    if request.method == "POST":
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data["password"])
            user.username = form.cleaned_data["email"]
            user.save()
            return redirect("sign_in")
    
    context = {
        "form": form
    }
    return render(request, "users/sign_up.html", context)

def sign_in(request):
    form = UserLoginForm()
    if request.method == "POST":
        form = UserLoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("home")
    context = {
        "form": form
    }
    return render(request, "users/sign_in.html", context)

def sign_out(request):
    if request.method == "POST":
        logout(request)
        return redirect("sign_in")
    
    return redirect("sign_in")

def home(request):
    return render(request, "users/home.html")