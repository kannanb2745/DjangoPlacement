from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('sign-in/', views.sign_in, name='sign_in'),
    path('sign-up/', views.signup, name='signup'),
    path('sign-out/', views.sign_out, name='sign_out'),
    
    # Student management URLs
    path('students/', views.student_list, name='student_list'),
    path('students/add/', views.student_add, name='student_add'),
    path('students/<int:pk>/edit/', views.student_edit, name='student_edit'),
    path('students/<int:pk>/delete/', views.student_delete, name='student_delete'),
    
    # Interview management URLs
    path('interviews/', views.interview_list, name='interview_list'),
    path('interviews/add/', views.interview_add, name='interview_add'),
    path('interviews/<int:pk>/edit/', views.interview_edit, name='interview_edit'),
    path('interviews/<int:pk>/delete/', views.interview_delete, name='interview_delete'),
    path('interviews/<int:pk>/results/', views.interview_results, name='interview_results'),
    
    # CSV export URL
    path('download-csv/', views.download_csv, name='download_csv'),
]