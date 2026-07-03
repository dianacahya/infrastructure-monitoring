from django.db import models
from django.contrib.auth.models import User

class ServerGroup(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Grup Server"
        verbose_name_plural = "Grup Server"

class Server(models.Model):
    STATUS_CHOICES = [
        ('up', 'Online'),
        ('down', 'Offline'),
        ('maintenance', 'Maintenance'),
        ('warning', 'Warning'),
    ]
    TYPE_CHOICES = [
        ('web', 'Web Server'),
        ('db', 'Database Server'),
        ('app', 'App Server'),
        ('cache', 'Cache Server'),
        ('storage', 'Storage Server'),
        ('other', 'Lainnya'),
    ]

    name = models.CharField(max_length=150)
    ip_address = models.GenericIPAddressField()
    hostname = models.CharField(max_length=200, blank=True)
    server_type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='web')
    group = models.ForeignKey(ServerGroup, on_delete=models.SET_NULL, null=True, blank=True, related_name='servers')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='up')
    os = models.CharField(max_length=100, blank=True, verbose_name="Sistem Operasi")
    cpu_cores = models.PositiveIntegerField(default=1)
    ram_gb = models.PositiveIntegerField(default=1)
    storage_gb = models.PositiveIntegerField(default=20)
    location = models.CharField(max_length=100, blank=True)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    added_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='servers_added')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.ip_address})"

    class Meta:
        verbose_name = "Server"
        verbose_name_plural = "Server"
        ordering = ['-created_at']

class UptimeLog(models.Model):
    server = models.ForeignKey(Server, on_delete=models.CASCADE, related_name='uptime_logs')
    status = models.CharField(max_length=20, choices=Server.STATUS_CHOICES)
    checked_at = models.DateTimeField(auto_now_add=True)
    response_time_ms = models.FloatField(null=True, blank=True)
    note = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return f"{self.server.name} - {self.status} @ {self.checked_at}"

    class Meta:
        ordering = ['-checked_at']

class Incident(models.Model):
    SEVERITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('critical', 'Critical'),
    ]
    STATUS_CHOICES = [
        ('open', 'Open'),
        ('investigating', 'Investigating'),
        ('resolved', 'Resolved'),
    ]

    title = models.CharField(max_length=200)
    server = models.ForeignKey(Server, on_delete=models.CASCADE, related_name='incidents')
    severity = models.CharField(max_length=20, choices=SEVERITY_CHOICES, default='medium')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='open')
    description = models.TextField()
    resolution = models.TextField(blank=True)
    reported_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='incidents_reported')
    assigned_to = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='incidents_assigned')
    started_at = models.DateTimeField()
    resolved_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"[{self.severity.upper()}] {self.title}"

    class Meta:
        ordering = ['-created_at']

class OnCallSchedule(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='oncall_schedules')
    start_date = models.DateField()
    end_date = models.DateField()
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.get_full_name() or self.user.username} ({self.start_date} - {self.end_date})"

    class Meta:
        ordering = ['start_date']

class Alert(models.Model):
    TYPE_CHOICES = [
        ('cpu', 'CPU Usage Tinggi'),
        ('ram', 'RAM Usage Tinggi'),
        ('disk', 'Disk Full'),
        ('down', 'Server Down'),
        ('response', 'Response Lambat'),
        ('custom', 'Custom'),
    ]
    STATUS_CHOICES = [
        ('active', 'Aktif'),
        ('acknowledged', 'Diakui'),
        ('resolved', 'Selesai'),
    ]

    server = models.ForeignKey(Server, on_delete=models.CASCADE, related_name='alerts')
    alert_type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    message = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    acknowledged_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    resolved_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.server.name} - {self.get_alert_type_display()}"

    class Meta:
        ordering = ['-created_at']
