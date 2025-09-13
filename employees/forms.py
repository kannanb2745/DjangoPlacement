from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Student, Interview, InterviewResult

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'batch', 'college', 'status', 'dsa_final_score', 'webd_final_score', 'react_final_score']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'batch': forms.TextInput(attrs={'class': 'form-control'}),
            'college': forms.TextInput(attrs={'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'dsa_final_score': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1', 'min': '0'}),
            'webd_final_score': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1', 'min': '0'}),
            'react_final_score': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1', 'min': '0'}),
        }

class InterviewForm(forms.ModelForm):
    class Meta:
        model = Interview
        fields = ['company_name', 'date']
        widgets = {
            'company_name': forms.TextInput(attrs={'class': 'form-control'}),
            'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }

class InterviewResultForm(forms.ModelForm):
    class Meta:
        model = InterviewResult
        fields = ['student', 'result']
        widgets = {
            'student': forms.Select(attrs={'class': 'form-select'}),
            'result': forms.Select(attrs={'class': 'form-select'}),
        }

class EmployeeSignupForm(UserCreationForm):
    name = forms.CharField(max_length=200, required=False, widget=forms.TextInput(attrs={'class': 'form-control'}))
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'class': 'form-control'}))

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].widget.attrs.update({'class': 'form-control'})
        self.fields['password2'].widget.attrs.update({'class': 'form-control'})

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        name = self.cleaned_data.get('name')
        if name:
            # Split name into first_name and last_name
            name_parts = name.strip().split(' ', 1)
            user.first_name = name_parts[0]
            if len(name_parts) > 1:
                user.last_name = name_parts[1]
        if commit:
            user.save()
        return user