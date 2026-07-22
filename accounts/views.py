from django.shortcuts import render
from django.http import HttpResponse
from django.db import connection
from django.views.decorators.csrf import csrf_exempt
from .models import Technicians

def login_page(request):
    return HttpResponse('''
<form method="POST" action="/login/">
<input name="username" placeholder="username"><br>
<input name="password" type="password"
placeholder="password"><br>
<button type="submit">Log In</button>
</form>
''')
# Create your views here.
 # goes inside accounts/views.py, replacing the marker comment
''''
@csrf_exempt
def login_view(request):
    username = request.POST.get('username')
    password = request.POST.get('password')
    query = "SELECT * FROM technicians WHERE username='" + username + "' AND password='" + password + "'"
    print('Running query:', query)  # watch this in the terminal during the demo
    with connection.cursor() as cursor:
        cursor.execute(query)
        row = cursor.fetchone()
    if row:
        return HttpResponse(f'Welcome {row[1]}')
    return HttpResponse('Invalid login')
    '''
# accounts/views.py - replace login_view with this SAFE version
# the Django ORM parameterises the query automatically
@csrf_exempt
def login_view(request):
    username = request.POST.get('username')
    password = request.POST.get('password')
    technician = Technicians.objects.filter(
        username=username, password=password
    ).first()
    if technician:
        return HttpResponse(f'Welcome {technician.username}')
    return HttpResponse('Invalid login')return HttpResponse('Invalid login')