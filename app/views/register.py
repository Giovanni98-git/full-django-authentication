from django.shortcuts import render

def RegisterView(request):
    return render(request, 'register.html')

