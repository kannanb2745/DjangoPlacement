from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponse, JsonResponse
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Student, Interview, InterviewResult, Employee
from .forms import StudentForm, InterviewForm, InterviewResultForm, EmployeeSignupForm
import csv

def home(request):
    """Home page view"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'employees/home.html', {'title': 'Placement Portal'})

@login_required
def dashboard(request):
    """Dashboard view for authenticated users"""
    students_count = Student.objects.filter(user=request.user).count()
    interviews_count = Interview.objects.filter(user=request.user).count()
    placed_count = Student.objects.filter(user=request.user, status='placed').count()
    
    context = {
        'title': 'Dashboard',
        'students_count': students_count,
        'interviews_count': interviews_count,
        'placed_count': placed_count,
    }
    return render(request, 'employees/dashboard.html', context)

def sign_in(request):
    """Sign in view"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'employees/sign_in.html', {'title': 'Sign In'})

def sign_out(request):
    """Sign out view"""
    logout(request)
    return redirect('home')

def signup(request):
    """Employee signup view"""
    if request.method == 'POST':
        form = EmployeeSignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            Employee.objects.create(user=user)
            messages.success(request, 'Account created successfully! Please sign in.')
            return redirect('sign_in')
    else:
        form = EmployeeSignupForm()
    return render(request, 'employees/signup.html', {'title': 'Sign Up', 'form': form})

@login_required
def student_list(request):
    """List all students with search and pagination"""
    query = request.GET.get('search', '')
    students = Student.objects.filter(user=request.user)
    
    if query:
        students = students.filter(
            Q(name__icontains=query) | 
            Q(batch__icontains=query) | 
            Q(college__icontains=query)
        )
    
    paginator = Paginator(students, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'title': 'Students',
        'page_obj': page_obj,
        'query': query,
    }
    return render(request, 'employees/student_list.html', context)

@login_required
def student_add(request):
    """Add new student"""
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            student = form.save(commit=False)
            student.user = request.user
            student.save()
            messages.success(request, 'Student added successfully!')
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'employees/student_form.html', {'title': 'Add Student', 'form': form})

@login_required
def student_edit(request, pk):
    """Edit existing student"""
    student = get_object_or_404(Student, pk=pk, user=request.user)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student updated successfully!')
            return redirect('student_list')
    else:
        form = StudentForm(instance=student)
    return render(request, 'employees/student_form.html', {'title': 'Edit Student', 'form': form, 'student': student})

@login_required
def student_delete(request, pk):
    """Delete student"""
    student = get_object_or_404(Student, pk=pk, user=request.user)
    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Student deleted successfully!')
        return redirect('student_list')
    return render(request, 'employees/student_delete.html', {'title': 'Delete Student', 'student': student})

@login_required
def interview_list(request):
    """List all interviews"""
    interviews = Interview.objects.filter(user=request.user)
    paginator = Paginator(interviews, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'title': 'Interviews',
        'page_obj': page_obj,
    }
    return render(request, 'employees/interview_list.html', context)

@login_required
def interview_add(request):
    """Add new interview"""
    if request.method == 'POST':
        form = InterviewForm(request.POST)
        if form.is_valid():
            interview = form.save(commit=False)
            interview.user = request.user
            interview.save()
            messages.success(request, 'Interview added successfully!')
            return redirect('interview_list')
    else:
        form = InterviewForm()
    return render(request, 'employees/interview_form.html', {'title': 'Add Interview', 'form': form})

@login_required
def interview_edit(request, pk):
    """Edit existing interview"""
    interview = get_object_or_404(Interview, pk=pk, user=request.user)
    if request.method == 'POST':
        form = InterviewForm(request.POST, instance=interview)
        if form.is_valid():
            form.save()
            messages.success(request, 'Interview updated successfully!')
            return redirect('interview_list')
    else:
        form = InterviewForm(instance=interview)
    return render(request, 'employees/interview_form.html', {'title': 'Edit Interview', 'form': form, 'interview': interview})

@login_required
def interview_delete(request, pk):
    """Delete interview"""
    interview = get_object_or_404(Interview, pk=pk, user=request.user)
    if request.method == 'POST':
        interview.delete()
        messages.success(request, 'Interview deleted successfully!')
        return redirect('interview_list')
    return render(request, 'employees/interview_delete.html', {'title': 'Delete Interview', 'interview': interview})

@login_required
def interview_results(request, pk):
    """Manage interview results"""
    interview = get_object_or_404(Interview, pk=pk, user=request.user)
    students = Student.objects.filter(user=request.user)
    results = InterviewResult.objects.filter(interview=interview)
    
    if request.method == 'POST':
        student_id = request.POST.get('student_id')
        result = request.POST.get('result')
        if student_id and result:
            student = get_object_or_404(Student, pk=student_id, user=request.user)
            InterviewResult.objects.update_or_create(
                student=student,
                interview=interview,
                defaults={'result': result}
            )
            messages.success(request, 'Result updated successfully!')
            return redirect('interview_results', pk=pk)
    
    context = {
        'title': f'Results - {interview.company_name}',
        'interview': interview,
        'students': students,
        'results': {r.student.id: r for r in results},
    }
    return render(request, 'employees/interview_results.html', context)

@login_required
def download_csv(request):
    """Download CSV report of all placement data"""
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="placement_data.csv"'
    
    writer = csv.writer(response)
    writer.writerow([
        'Student ID', 'Student Name', 'Batch', 'College', 'Status',
        'DSA Score', 'WebD Score', 'React Score',
        'Interview Company', 'Interview Date', 'Result'
    ])
    
    results = InterviewResult.objects.filter(interview__user=request.user).select_related(
        'student', 'interview'
    )
    
    for result in results:
        writer.writerow([
            result.student.id,
            result.student.name,
            result.student.batch,
            result.student.college,
            result.student.status,
            result.student.dsa_final_score,
            result.student.webd_final_score,
            result.student.react_final_score,
            result.interview.company_name,
            result.interview.date,
            result.result,
        ])
    
    return response
