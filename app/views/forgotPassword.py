from django.conf import settings
from django.shortcuts import redirect, render
from django.contrib.auth.models import User
from django.urls import reverse
from app.models import PasswordReset
from django.core.mail import EmailMessage
from django.contrib import messages


def ForgotPassword(request):

    if request.method == 'POST' :
        email = request.POST.get('email')

        try:
            user = User.objects.get(email=email)

            # Create a password reset id
            new_password_reset = PasswordReset(user=user)
            new_password_reset.save()

            # create passwoerd reset url
            password_reset_url = reverse('reset-password', kwargs={'reset_id': new_password_reset.reset_id})

            # email content
            email_subject = "Password Reset Request"
            email_body = f'Reset your password using the following link: \n {request.scheme}://{request.get_host()}{password_reset_url}'

            email_message = EmailMessage(
                email_subject,
                email_body,
                settings.EMAIL_HOST_USER,
                [email],
                )
            email_message.fail_silently=True,
            email_message.send()
            
            return redirect('password-reset-sent', reset_id=new_password_reset.reset_id)
            
        
        except User.DoesNotExist:
            messages.error(request, f"No user with email {email} found.")
            return redirect('forgot-password')
    
    return render(request, 'forgot_password.html')