from django.db import models

from django.contrib.auth.models import AbstractUser

# Create your models here.

class User(AbstractUser):

  phone = models.CharField(max_length=15, unique=True)

  ROLE_CHOICES=(

    ('employer','employer'),

    ('job_seeker','job_seeker')
  )

  role=models.CharField(max_length=200,choices=ROLE_CHOICES)

class EmployerProfile(models.Model):

    user = models.OneToOneField(
        User, on_delete=models.CASCADE, related_name="employer_profile"
    )

    company_name = models.CharField(max_length=255, blank=True)
    
    description = models.TextField(blank=True)

    location = models.CharField(max_length=255, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):

        return self.company_name or self.user.username

class JobSeekerProfile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    qualification = models.CharField(max_length=200)

    skills = models.TextField()

    experience = models.PositiveIntegerField(default=0)

    resume = models.FileField(
        upload_to='resumes/',
        blank=True,
        null=True
    )

    location = models.CharField(max_length=200)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.user.username

from django.db.models.signals import post_save

def employer_profile_creation(sender,instance,created,**kwargs):

  if created and instance.role=='employer':

    EmployerProfile.objects.create(user=instance)

def jobseeker_profile_creation(sender,instance,created,**kwargs):

  if created and instance.role=='job_seeker':

    JobSeekerProfile.objects.create(user=instance)

post_save.connect(employer_profile_creation,User)
post_save.connect(jobseeker_profile_creation,User)

from django.core.mail import send_mail

def send_email_after_signup(sender,instance,created,**kwargs):

  if created and instance.role=='job_seeker':

    send_mail(
            
            subject="Welcome to Job Portal Platform",
            message="Your account has been created successfully.",
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[instance.email],
            fail_silently=False
        )

post_save.connect(send_email_after_signup,User)
