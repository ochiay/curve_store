from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required

from django.http import HttpResponse
from django.shortcuts import render

from .forms import LoginForm


def user_login(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            _cd = form.cleaned_data
            user = authenticate(
                request,
                username=_cd['username'],
                password=_cd['password'],
            )
            if user is not None:
                if user.is_active:
                    login(request, user)
                    return HttpResponse("access")
                else:
                    return HttpResponse("denied")
            else:
                return HttpResponse("Invalid login")
    else:
        form = LoginForm()
    return render(request, 'account/login.djhtml', {'form': form})


def dashboard(request):
    return render(
        request,
        'account/dashboard.djhtml',
    )
