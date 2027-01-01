from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.utils.http import url_has_allowed_host_and_scheme

from .forms import SignupForm, LoginForm


# 회원가입
def signup(request):
    if request.user.is_authenticated:
        return redirect('ideas:list')

    if request.method == 'POST':
        form = SignupForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('ideas:list')
    else:
        form = SignupForm()

    return render(request, 'accounts/signup.html', {
        'form': form,
    })


# 로그인
def login_view(request):
    if request.user.is_authenticated:
        return redirect('ideas:list')

    next_url = request.POST.get('next') or request.GET.get('next', '')

    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)

        if form.is_valid():
            login(request, form.get_user())

            if url_has_allowed_host_and_scheme(
                next_url,
                allowed_hosts={request.get_host()},
                require_https=request.is_secure()
            ):
                return redirect(next_url)

            return redirect('ideas:list')
    else:
        form = LoginForm()

    return render(request, 'accounts/login.html', {
        'form': form,
        'next': next_url,
    })


# 로그아웃
@login_required
@require_POST
def logout_view(request):
    logout(request)
    return redirect('ideas:list')