from django.contrib import admin
from .models import Server, ServerGroup, Incident, UptimeLog, Alert, OnCallSchedule

@admin.register(ServerGroup)
class ServerGroupAdmin(admin.ModelAdmin):
    list_display = ['name', 'description', 'created_at']

@admin.register(Server)
class ServerAdmin(admin.ModelAdmin):
    list_display = ['name', 'ip_address', 'server_type', 'status', 'location', 'is_active']
    list_filter = ['status', 'server_type', 'is_active']
    search_fields = ['name', 'ip_address', 'hostname']

@admin.register(Incident)
class IncidentAdmin(admin.ModelAdmin):
    list_display = ['title', 'server', 'severity', 'status', 'reported_by', 'created_at']
    list_filter = ['severity', 'status']

@admin.register(UptimeLog)
class UptimeLogAdmin(admin.ModelAdmin):
    list_display = ['server', 'status', 'response_time_ms', 'checked_at']

@admin.register(Alert)
class AlertAdmin(admin.ModelAdmin):
    list_display = ['server', 'alert_type', 'status', 'created_at']

@admin.register(OnCallSchedule)
class OnCallScheduleAdmin(admin.ModelAdmin):
    list_display = ['user', 'start_date', 'end_date']
