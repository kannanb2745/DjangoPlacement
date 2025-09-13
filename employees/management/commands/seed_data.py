from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from employees.models import Employee, Student, Interview, InterviewResult
from datetime import date, timedelta

class Command(BaseCommand):
    help = 'Create seed data for the Placement Portal'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Creating seed data...'))
        
        # Create a test employee if not exists
        if not User.objects.filter(username='testuser').exists():
            user = User.objects.create_user(
                username='testuser',
                email='test@example.com',
                password='testpass123',
                first_name='Test',
                last_name='Employee'
            )
            employee = Employee.objects.create(user=user)
            self.stdout.write(f'Created test user: {user.username}')
        else:
            user = User.objects.get(username='testuser')
            employee = Employee.objects.get(user=user)
            
        # Create sample students
        sample_students = [
            {
                'name': 'John Doe',
                'batch': 'Batch 2024-A',
                'college': 'ABC Engineering College',
                'status': 'placed',
                'dsa_final_score': 85.5,
                'webd_final_score': 90.0,
                'react_final_score': 88.5,
            },
            {
                'name': 'Jane Smith',
                'batch': 'Batch 2024-A',
                'college': 'XYZ Institute of Technology',
                'status': 'not_placed',
                'dsa_final_score': 78.0,
                'webd_final_score': 82.5,
                'react_final_score': 85.0,
            },
            {
                'name': 'Mike Johnson',
                'batch': 'Batch 2024-B',
                'college': 'DEF University',
                'status': 'placed',
                'dsa_final_score': 92.0,
                'webd_final_score': 89.5,
                'react_final_score': 91.0,
            },
            {
                'name': 'Sarah Wilson',
                'batch': 'Batch 2024-B',
                'college': 'GHI College of Engineering',
                'status': 'not_placed',
                'dsa_final_score': 81.5,
                'webd_final_score': 87.0,
                'react_final_score': 79.5,
            },
            {
                'name': 'David Brown',
                'batch': 'Batch 2024-A',
                'college': 'JKL Technical Institute',
                'status': 'placed',
                'dsa_final_score': 88.0,
                'webd_final_score': 85.5,
                'react_final_score': 90.5,
            },
        ]
        
        for student_data in sample_students:
            student, created = Student.objects.get_or_create(
                name=student_data['name'],
                user=user,
                defaults=student_data
            )
            if created:
                self.stdout.write(f'Created student: {student.name}')
        
        # Create sample interviews
        sample_interviews = [
            {
                'company_name': 'Google',
                'date': date.today() + timedelta(days=7),
            },
            {
                'company_name': 'Microsoft',
                'date': date.today() + timedelta(days=14),
            },
            {
                'company_name': 'Amazon',
                'date': date.today() + timedelta(days=21),
            },
            {
                'company_name': 'Meta',
                'date': date.today() + timedelta(days=28),
            },
        ]
        
        for interview_data in sample_interviews:
            interview, created = Interview.objects.get_or_create(
                company_name=interview_data['company_name'],
                user=user,
                defaults=interview_data
            )
            if created:
                self.stdout.write(f'Created interview: {interview.company_name}')
        
        # Create some sample interview results
        students = Student.objects.filter(user=user)
        interviews = Interview.objects.filter(user=user)
        
        if students.exists() and interviews.exists():
            # Assign results for some student-interview combinations
            sample_results = [
                (students.get(name='John Doe'), interviews.get(company_name='Google'), 'pass'),
                (students.get(name='Jane Smith'), interviews.get(company_name='Google'), 'fail'),
                (students.get(name='Mike Johnson'), interviews.get(company_name='Microsoft'), 'pass'),
                (students.get(name='Sarah Wilson'), interviews.get(company_name='Microsoft'), 'on_hold'),
                (students.get(name='David Brown'), interviews.get(company_name='Amazon'), 'pass'),
            ]
            
            for student, interview, result in sample_results:
                interview_result, created = InterviewResult.objects.get_or_create(
                    student=student,
                    interview=interview,
                    defaults={'result': result}
                )
                if created:
                    self.stdout.write(f'Created result: {student.name} - {interview.company_name} - {result}')
        
        self.stdout.write(self.style.SUCCESS('Seed data created successfully!'))
        self.stdout.write(self.style.WARNING('Test login credentials:'))
        self.stdout.write(self.style.WARNING('Username: testuser'))
        self.stdout.write(self.style.WARNING('Password: testpass123'))