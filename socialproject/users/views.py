from django.http import HttpResponse
from django.shortcuts import render
from django.contrib.auth import authenticate,login
from .forms import LoginForm,UserRegistarationForm
from django.contrib.auth.decorators import login_required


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

@login_required   # decorators to make the index for only logged in users 
def index(request):
    return render(request,'users/index.html')



def register(request):
    if request.method == 'POST':
        user_form = UserRegistarationForm(request.POST)
        if user_form.is_valid():
            new_user = user_form.save(commit= False)    #creating new user but not saved yet
            new_user.set_password(user_form.cleaned_data['password'])
            new_user.save()
            return render(request,'users/register_done.html')

    else:
        user_form = UserRegistarationForm()

    return render(request,'users/register.html', {'user_form': user_form})