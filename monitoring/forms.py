from django import forms
from django.contrib.auth.models import User
from .models import Server, ServerGroup, Incident, Alert, OnCallSchedule, UptimeLog


class ServerForm(forms.ModelForm):
    class Meta:
        model = Server
        fields = ['name', 'ip_address', 'hostname', 'server_type', 'group', 'status', 'os', 'cpu_cores', 'ram_gb', 'storage_gb', 'location', 'description']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nama Server'}),
            'ip_address': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '192.168.1.1'}),
            'hostname': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'server.example.com'}),
            'server_type': forms.Select(attrs={'class': 'form-select'}),
            'group': forms.Select(attrs={'class': 'form-select'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'os': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ubuntu 22.04 LTS'}),
            'cpu_cores': forms.NumberInput(attrs={'class': 'form-control'}),
            'ram_gb': forms.NumberInput(attrs={'class': 'form-control'}),
            'storage_gb': forms.NumberInput(attrs={'class': 'form-control'}),
            'location': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Jakarta DC-1'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }


class IncidentForm(forms.ModelForm):
    class Meta:
        model = Incident
        fields = ['title', 'server', 'severity', 'status', 'description', 'assigned_to', 'started_at', 'resolution']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'server': forms.Select(attrs={'class': 'form-select'}),
            'severity': forms.Select(attrs={'class': 'form-select'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'assigned_to': forms.Select(attrs={'class': 'form-select'}),
            'started_at': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'resolution': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }


class AlertForm(forms.ModelForm):
    class Meta:
        model = Alert
        fields = ['server', 'alert_type', 'message', 'status']
        widgets = {
            'server': forms.Select(attrs={'class': 'form-select'}),
            'alert_type': forms.Select(attrs={'class': 'form-select'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'status': forms.Select(attrs={'class': 'form-select'}),
        }


class OnCallForm(forms.ModelForm):
    class Meta:
        model = OnCallSchedule
        fields = ['user', 'start_date', 'end_date', 'notes']
        widgets = {
            'user': forms.Select(attrs={'class': 'form-select'}),
            'start_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'end_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }


class UptimeLogForm(forms.ModelForm):
    class Meta:
        model = UptimeLog
        fields = ['status', 'response_time_ms', 'note']
        widgets = {
            'status': forms.Select(attrs={'class': 'form-select'}),
            'response_time_ms': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'ms'}),
            'note': forms.TextInput(attrs={'class': 'form-control'}),
        }
