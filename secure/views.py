from django.contrib.auth import authenticate, login
from django.shortcuts import render
from .forms import LoginForm, SearchForm
from core.models import Courses

# Create your views here.


def login_view(request):
    form = LoginForm(request.GET or None)
    context = {'query': '', 'message': '', 'form': form, 'secure': 1}

    if form.is_valid():
        username = form.cleaned_data.get('username', None)
        password = form.cleaned_data.get('password', None)
        user = authenticate(username=username, password=password)

        if user:
            login(request, user)
            msg = "Logged In"
        else:
            msg = "No user exists with this parameters"
        context['message'] = msg

    return render(request, 'login.html', context)


def search_view(request):
    msg = f"{request.user.username} - {request.user.id}\n"
    form = SearchForm(request.GET or None)
    results = list()

    if form.is_valid():
        results = Courses.objects.filter(title__contains=form.cleaned_data.get('keyword'), user_id=request.user.id)
    else:
        results = Courses.objects.filter(user_id=request.user.id)


    context = {
        'raw_results': results,
        'form': form,
        'query': results.query,
        'secure': 1
    }

    return render(request, 'search.html', context)
