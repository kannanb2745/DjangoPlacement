from django.db import models
from django.contrib.auth.models import User

class Employee(models.Model):
    """
    Employee model that extends Django's built-in User model
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.user.username} ({self.user.email})"

class Student(models.Model):
    """
    Student model for managing student placement data
    """
    STATUS_CHOICES = [
        ('placed', 'Placed'),
        ('not_placed', 'Not Placed'),
    ]
    
    name = models.CharField(max_length=200)
    batch = models.CharField(max_length=100)
    college = models.CharField(max_length=200)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='not_placed')
    dsa_final_score = models.FloatField(default=0.0, verbose_name="DSA Final Score")
    webd_final_score = models.FloatField(default=0.0, verbose_name="WebD Final Score") 
    react_final_score = models.FloatField(default=0.0, verbose_name="React Final Score")
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='students')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.name} - {self.batch}"
    
    class Meta:
        ordering = ['-created_at']

class Interview(models.Model):
    """
    Interview model for managing company interviews
    """
    company_name = models.CharField(max_length=200)
    date = models.DateField()
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='interviews')
    students = models.ManyToManyField(Student, through='InterviewResult', related_name='interviews')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.company_name} - {self.date}"
    
    class Meta:
        ordering = ['-date']

class InterviewResult(models.Model):
    """
    Interview result model for mapping student results in interviews
    """
    RESULT_CHOICES = [
        ('pass', 'Pass'),
        ('fail', 'Fail'),
        ('on_hold', 'On Hold'),
        ('not_attempted', 'Did Not Attempt'),
    ]
    
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    interview = models.ForeignKey(Interview, on_delete=models.CASCADE)
    result = models.CharField(max_length=20, choices=RESULT_CHOICES, default='not_attempted')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.student.name} - {self.interview.company_name} - {self.result}"
    
    class Meta:
        unique_together = ['student', 'interview']
        ordering = ['-created_at']
