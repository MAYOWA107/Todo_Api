from django.db.models.signals import post_save
from django.conf import settings
from django.dispatch import receiver
from .models import OtpToken
from django.core.mail import send_mail
from django.utils import timezone
from datetime import timedelta



@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_token(sender, instance, created, **kwargs):
    if created: 
        if instance.is_superuser:
            pass
        else:
            OtpToken.objects.create(user=instance, otp_expires_at=timezone.now() + timedelta(minutes=10))
         
        #email credential
        otp = OtpToken.objects.filter(user=instance).last()
        subject = 'Email Verification'
        message = f""" 
                        Hi {instance.username}, here is your otp {otp.otp_code}.
                        It expires in 10 minutes.

                        click this link to verify your account. http://127.0.0.1:8000/verify_otp/
                """
        sender = "ogunkoyamayowa77@gmail.com"
        receiver = [instance.email]


        #send email
        send_mail(
            subject,
            message,
            sender,
            receiver,
            fail_silently = False,
        )