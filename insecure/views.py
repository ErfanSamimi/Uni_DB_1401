from django.contrib.auth import authenticate, login
from django.shortcuts import render
from .forms import LoginForm, SearchForm
from django.db import connection
from sqlite3 import Warning as SqliteWarning
from django.db.utils import ProgrammingError
from core.models import Courses
from django.contrib.auth.decorators import login_required
from django.db import connections


# Create your views here.


def dictfetchall(cursor):
    "Return all rows from a cursor as a dict"
    columns = [col[0] for col in cursor.description]
    return [
        dict(zip(columns, row))
        for row in cursor.fetchall()
    ]



def login_view(request):
    form = LoginForm(request.GET or None)
    context = {'query': '', 'message': '', 'form': form}

    if form.is_valid():
        username = form.cleaned_data.get('username', None)
        password = form.cleaned_data.get('password', None)
        result = None
        query = f"SELECT username, password FROM core_user WHERE username = '{username}' AND password = '{password}'"
        context['query'] = query

        with connection.cursor() as cursor:

            try:
                cursor.execute(query)
            except ProgrammingError:
                #More than one SQL query exists
                try:
                    cursor.executescript(query)
                except:
                    pass

            finally:
                result = cursor.fetchone()


        if result:
            msg = f"username = {username} | password = {password}"
            user = authenticate(username=username, password=password)
            login(request, user)
        else:
            msg = "No user exists with this parameters"
        context['message'] = msg

    return render(request, 'login.html', context)



@login_required(login_url='insecure-login')
def search_view(request):

    form = SearchForm(request.GET or None)
    results = list()
    query = f"""SELECT * FROM core_courses WHERE user_id = {request.user.id}"""

    if form.is_valid():
        query = f"SELECT * FROM core_courses WHERE title LIKE '%{form.cleaned_data.get('keyword')}%' AND user_id = {request.user.id}"


    print(query)
    # results = Courses.objects.raw(query)
    with connection.cursor() as cursor:
        cursor.execute(query)
        results = dictfetchall(cursor)

    print(list(results))
    print(len(results))

    context = {
        'raw_results': results,
        'form': form,
        'query': query
    }

    return render(request, 'search.html', context)
