from django.shortcuts import redirect, render
from django.contrib.auth import authenticate, login 
from django.contrib import messages

def LoginView(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)

            return redirect('home')
        
        else:
            messages.error(request, 'Invalid username or password.')
            redirect('login')
    return render(request, 'login.html')