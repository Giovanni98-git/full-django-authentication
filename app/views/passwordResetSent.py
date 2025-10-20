from django.shortcuts import redirect, render
from app.models import PasswordReset
from django.contrib import messages

def PasswordResetSent(request, reset_id):

    if PasswordReset.objects.filter(reset_id=reset_id).exists():  
        return render(request, 'password_reset_sent.html')
    else:
        messages.error(request, "Invalid reset id")
        return redirect('forgot-password')
    
