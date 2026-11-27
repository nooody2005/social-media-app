from django.http import HttpResponse
from django.shortcuts import render
from django.contrib.auth import authenticate,login

# from socialproject.users.forms import LoginForm
from .forms import LoginForm
# Create your views here.

# view can recieve only the default mehtod = GET .. so we must handle post request
def user_login(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            user = authenticate(request,username=data['username'],password=data['password'])
            if user is not None:
                login(request,user)
                return HttpResponse("user authenticated and logged in")
            else:
                return HttpResponse("Invalid Credentials")


# prepare the fields of form to be shown
    else:
        form = LoginForm()

    return render(request,'users/login.html',{ 'form':form })