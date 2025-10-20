from django.utils import timezone
from django.shortcuts import redirect, render
from app.models import PasswordReset
from django.contrib import messages

def ResetPassword(request, reset_id):

    try:
        password_reset_id =PasswordReset.objects.get(reset_id=reset_id)

        if request.method == 'POST':
            password = request.POST.get('password')
            confirm_password = request.POST.get('confirm_password')

            passwords_have_error = False

            if password != confirm_password:
                messages.error(request, "Passwords do not match")
                passwords_have_error = True
            
            if len(password) < 5:
                messages.error(request, "Password must be at least 5 characters long")
                passwords_have_error = True
            
            expiration_time = password_reset_id.created_when + timezone.timedelta(minutes=10)

            if timezone.now() > expiration_time:
                passwords_have_error = True
                messages.error(request, "Reset link has expired")
            
            if not passwords_have_error:
                user = password_reset_id.user
                user.set_password(password)
                user.save()
                password_reset_id.delete()
                messages.success(request, "Password reset, Proceed to login")
                return redirect('login')
            else:
                return redirect('reset-password', reset_id=reset_id)

    
    except PasswordReset.DoesNotExist:
        messages.error(request, "Invalid reset id")
        return redirect('forgot-password')
    return render(request, 'reset_password.html')