from django import forms
from .models import Job
from .models import Application

class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = ['title', 'description', 'budget', 'deadline', 'status']

class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ['proposal_text', 'Expected_price']