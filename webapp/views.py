from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegisterForm
from django.contrib.auth import authenticate,login,logout

def home(request):
    return render(request, 'home.html')

def about(request):
    # if request.use.is_authenticated:
    #     return render(request,'about.html')
    # else:
        return render(request, 'about.html')

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Registration successful. You can now login.")
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})

@login_required(login_url='login')
def welcome(request):
    return render(request, 'welcome.html')


def adminpage(request):
     return render(request,'admin.html')

def loginpage(request):
     return render(request,'log.html')


from django.contrib.auth.views import LoginView
from django.urls import reverse_lazy

class CustomLoginView(LoginView):
    template_name = 'log.html'

    def get_success_url(self):
        user = self.request.user
        if user.is_superuser or user.is_staff:
            return reverse_lazy('adminpage')
        return reverse_lazy('welcome')


from django.contrib.auth.decorators import login_required, user_passes_test

@login_required
def welcome(request):
    return render(request, 'welcome.html')

@user_passes_test(lambda u: u.is_staff or u.is_superuser)
def adminpage(request):
    return render(request, 'admin.html')
