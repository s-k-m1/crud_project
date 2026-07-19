from django.shortcuts import render, redirect
from django.contrib import messages

from django.contrib.auth.models import User

from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm

# Create your views here.

def registerPage(request):
    if request.method == "POST":
        #receive form data[i.e. data is received in the form of dictionary]
        data = request.POST
        #receive(get) individual data
        fn = data["firstName"]
        ln = data["lastName"]
        em = data["email"]
        uname = data["userName"]
        password = data["password"]
        confirm_password = data["confirmPassword"]


        if password == confirm_password:

            #check email already exists
            if User.objects.filter(email=em).exists():
                messages.error(request, "Email already exists")
                return redirect('register_page')
            

            #check username already exists
            if User.objects.filter(username=uname).exists():
                messages.error(request, "Username already exists")
                return redirect('register_page')
            

            User.objects.create_user(first_name=fn, last_name=ln, email=em, username=uname, password=password)
            messages.success(request, "Register successfully")
            return redirect('register_page')
        else:
            #password does match
            messages.error(request, "Password does not match")
            return redirect('register_page')



    return render(request, "auth/Register.html")



def loginPage(request):
    if request.method == "POST":
        #receive form data[i.e. data is received in the form of dictionary]
        data = request.POST
        #receive individaul data
        uname = data["userName"]
        password = data["password"]

        user = authenticate(request, username=uname, password=password)  #gives user or None

        if user is not None:   #if user
            login(request, user)            #add(create) session
            # return redirect('add_student')
            return redirect('student_list')
        else:
            messages.error(request, "Incorrect username or password")
            return redirect('login_page')


    return render(request, "auth/Login.html")


def logoutFun(request):
    logout(request)     #destroy session
    messages.success(request, "Logout successfully")
    return redirect('login_page')


@login_required(login_url='login_page')
def profilePage(request):
    user = request.user
    return render(request, "profile/Profile.html", {"user":user})


@login_required(login_url='login_page')
def changePasswordPage(request):
    form = PasswordChangeForm(user=request.user)
    if request.method == "POST":
        #receive form data
        form = PasswordChangeForm(user=request.user, data=request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Password change successfully.")
            return redirect('login_page')

    return render(request, "auth/ChangePassword.html", {"form":form})  #{"key":value}==> dictionary