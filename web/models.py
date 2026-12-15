from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.
class User(AbstractUser):
    ROLE_CHOICES = (
        ('candidate','Candidate'),
        ('employer','Employer'),
        ('admin','Admin'),
    )
    role = models.CharField(max_length=20,choices=ROLE_CHOICES,default='candidate')
    phone = models.CharField(max_length=15,unique=True)
    package = models.ForeignKey('WebPackage', on_delete=models.SET_NULL, null=True, blank=True)
    package_purchased_at = models.DateTimeField(null=True, blank=True)
    class Meta:
        db_table = 'users'

    def __str__(self):
        return f"{self.user_name} ({self.role})"


class WebCompany(models.Model):
    employer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='companies')
    name = models.CharField(max_length=255)
    email = models.EmailField(max_length=255, blank=True, null=True)
    website = models.URLField(blank=True, null=True)
    location = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'web_companies'

    def __str__(self):
        return self.name


class WebPackage(models.Model):
    PACKAGE_FOR_CHOICES = (
        ('candidate', 'Candidate'),
        ('employer', 'Employer'),
    )
    name = models.CharField(max_length=100)
    package_for = models.CharField(max_length=20, choices=PACKAGE_FOR_CHOICES, default='employer')
    price = models.DecimalField(max_digits=10, decimal_places=2)
    job_limit = models.PositiveIntegerField(default=0)
    duration_days = models.PositiveIntegerField(default=30)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'web_packages'

    def __str__(self):
        return f"{self.name} - {self.get_package_for_display()} (₹{self.price})"

class WebJob(models.Model):
    JOB_TYPE_CHOICES = (
        ('full_time', 'Full Time'),
        ('part_time', 'Part Time'),
        ('hybrid', 'Hybrid'),
        ('remote', 'Remote'),
        ('contract', 'Contract'),
        ('internship', 'Internship'),
    )
    company = models.ForeignKey(WebCompany, on_delete=models.CASCADE, related_name='jobs')
    title = models.CharField(max_length=255)
    role = models.CharField(max_length=150, blank=True, null=True)
    description = models.TextField()
    key_skills = models.CharField(max_length=500, blank=True, null=True)
    location = models.CharField(max_length=255)
    salary_range = models.CharField(max_length=100, blank=True, null=True)
    job_type = models.CharField(max_length=20, choices=JOB_TYPE_CHOICES, default='full_time')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'web_jobs'

    def __str__(self):
        return f"{self.title} - {self.company.name}"


class WebResume(models.Model):
    candidate = models.ForeignKey(User, on_delete=models.CASCADE, related_name='resumes')
    title = models.CharField(max_length=255)
    file = models.FileField(upload_to='resumes/')
    skills = models.CharField(max_length=500, blank=True, null=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'web_resumes'

    def __str__(self):
        return f"{self.candidate.username} - {self.title}"


class WebApplication(models.Model):
    STATUS_CHOICES = (
        ('applied', 'Applied'),
        ('shortlisted', 'Shortlisted'),
        ('rejected', 'Rejected'),
        ('hired', 'Hired'),
    )
    job = models.ForeignKey(WebJob, on_delete=models.CASCADE, related_name='applications')
    candidate = models.ForeignKey(User, on_delete=models.CASCADE, related_name='applications')
    resume = models.ForeignKey(WebResume, on_delete=models.SET_NULL, null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='applied')
    applied_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'web_applications'
        unique_together = ('job', 'candidate')

    def __str__(self):
        return f"{self.candidate.username} -> {self.job.title} ({self.status})"