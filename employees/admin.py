from django.contrib import admin
from .models import Employee, Student, Interview, InterviewResult

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['user', 'created_at', 'updated_at']
    list_filter = ['created_at']
    search_fields = ['user__username', 'user__email']

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['name', 'batch', 'college', 'status', 'dsa_final_score', 'webd_final_score', 'react_final_score']
    list_filter = ['status', 'batch', 'college', 'created_at']
    search_fields = ['name', 'batch', 'college']
    ordering = ['-created_at']

@admin.register(Interview)
class InterviewAdmin(admin.ModelAdmin):
    list_display = ['company_name', 'date', 'user', 'created_at']
    list_filter = ['date', 'company_name', 'created_at']
    search_fields = ['company_name']
    ordering = ['-date']

@admin.register(InterviewResult)
class InterviewResultAdmin(admin.ModelAdmin):
    list_display = ['student', 'interview', 'result', 'created_at']
    list_filter = ['result', 'interview__company_name', 'created_at']
    search_fields = ['student__name', 'interview__company_name']
    ordering = ['-created_at']
