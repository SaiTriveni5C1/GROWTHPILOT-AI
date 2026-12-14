
from django import forms
from .models import Lead,FollowUp


class LeadForm(forms.ModelForm):

    class Meta:
        model = Lead
        fields = [
            'name',
            'email',
            'phone',
            'company',
            'source',
            'status'
        ]

        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter customer name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Enter email'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter phone number'}),
            'company': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter company'}),
            'source': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Website, Social Media, Referral'}),
            'status': forms.Select(attrs={'class': 'form-control'}),
        }

from .models import FollowUp


class FollowUpForm(forms.ModelForm):

    class Meta:
        model = FollowUp
        fields = [
            'lead',
            'follow_up_date',
            'channel',
            'message',
        ]

        widgets = {
            'follow_up_date': forms.DateInput(
                attrs={'type': 'date', 'class': 'form-control'}
            ),
            'lead': forms.Select(attrs={'class': 'form-control'}),
            'channel': forms.Select(attrs={'class': 'form-control'}),
            'message': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 5,
                    'placeholder': 'Enter your follow-up message'
                }
            ),
        }

