from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Count, Q
from django.utils import timezone
from datetime import timedelta
from .models import Server, ServerGroup, Incident, UptimeLog, Alert, OnCallSchedule
from .forms import ServerForm, IncidentForm, AlertForm, OnCallForm, UptimeLogForm


@login_required
def dashboard(request):
    total_servers = Server.objects.filter(is_active=True).count()
    servers_up = Server.objects.filter(status='up', is_active=True).count()
    servers_down = Server.objects.filter(status='down', is_active=True).count()
    servers_maintenance = Server.objects.filter(status='maintenance', is_active=True).count()
    open_incidents = Incident.objects.filter(status__in=['open', 'investigating']).count()
    active_alerts = Alert.objects.filter(status='active').count()
    critical_incidents = Incident.objects.filter(severity='critical', status__in=['open', 'investigating'])
    recent_incidents = Incident.objects.select_related('server', 'reported_by').order_by('-created_at')[:5]
    recent_alerts = Alert.objects.select_related('server').filter(status='active').order_by('-created_at')[:5]
    servers_list = Server.objects.filter(is_active=True).select_related('group').order_by('status')[:10]
    today = timezone.now().date()
    oncall_today = OnCallSchedule.objects.filter(start_date__lte=today, end_date__gte=today).select_related('user')

    context = {
        'total_servers': total_servers,
        'servers_up': servers_up,
        'servers_down': servers_down,
        'servers_maintenance': servers_maintenance,
        'open_incidents': open_incidents,
        'active_alerts': active_alerts,
        'critical_incidents': critical_incidents,
        'recent_incidents': recent_incidents,
        'recent_alerts': recent_alerts,
        'servers_list': servers_list,
        'oncall_today': oncall_today,
        'uptime_percent': round((servers_up / total_servers * 100) if total_servers > 0 else 0, 1),
    }
    return render(request, 'monitoring/dashboard.html', context)


# ---- SERVER VIEWS ----
@login_required
def server_list(request):
    q = request.GET.get('q', '')
    status = request.GET.get('status', '')
    servers = Server.objects.filter(is_active=True).select_related('group', 'added_by')
    if q:
        servers = servers.filter(Q(name__icontains=q) | Q(ip_address__icontains=q) | Q(hostname__icontains=q))
    if status:
        servers = servers.filter(status=status)
    groups = ServerGroup.objects.all()
    return render(request, 'monitoring/server_list.html', {'servers': servers, 'groups': groups, 'q': q, 'status_filter': status})


@login_required
def server_detail(request, pk):
    server = get_object_or_404(Server, pk=pk)
    logs = server.uptime_logs.order_by('-checked_at')[:20]
    incidents = server.incidents.order_by('-created_at')[:10]
    alerts = server.alerts.order_by('-created_at')[:10]
    return render(request, 'monitoring/server_detail.html', {'server': server, 'logs': logs, 'incidents': incidents, 'alerts': alerts})


@login_required
def server_create(request):
    if request.method == 'POST':
        form = ServerForm(request.POST)
        if form.is_valid():
            server = form.save(commit=False)
            server.added_by = request.user
            server.save()
            messages.success(request, f'Server "{server.name}" berhasil ditambahkan!')
            return redirect('server_list')
    else:
        form = ServerForm()
    return render(request, 'monitoring/server_form.html', {'form': form, 'title': 'Tambah Server'})


@login_required
def server_edit(request, pk):
    server = get_object_or_404(Server, pk=pk)
    if request.method == 'POST':
        form = ServerForm(request.POST, instance=server)
        if form.is_valid():
            form.save()
            messages.success(request, f'Server "{server.name}" berhasil diperbarui!')
            return redirect('server_list')
    else:
        form = ServerForm(instance=server)
    return render(request, 'monitoring/server_form.html', {'form': form, 'title': 'Edit Server', 'server': server})


@login_required
def server_delete(request, pk):
    server = get_object_or_404(Server, pk=pk)
    if request.method == 'POST':
        name = server.name
        server.is_active = False
        server.save()
        messages.success(request, f'Server "{name}" berhasil dihapus!')
        return redirect('server_list')
    return render(request, 'monitoring/confirm_delete.html', {'object': server, 'type': 'Server'})


@login_required
def update_server_status(request, pk):
    server = get_object_or_404(Server, pk=pk)
    if request.method == 'POST':
        new_status = request.POST.get('status')
        if new_status in dict(Server.STATUS_CHOICES):
            old_status = server.status
            server.status = new_status
            server.save()
            UptimeLog.objects.create(server=server, status=new_status, note=f"Status diubah dari {old_status} ke {new_status} oleh {request.user.username}")
            messages.success(request, f'Status server diperbarui ke {server.get_status_display()}')
    return redirect('server_detail', pk=pk)


# ---- INCIDENT VIEWS ----
@login_required
def incident_list(request):
    severity = request.GET.get('severity', '')
    status = request.GET.get('status', '')
    incidents = Incident.objects.select_related('server', 'reported_by', 'assigned_to').order_by('-created_at')
    if severity:
        incidents = incidents.filter(severity=severity)
    if status:
        incidents = incidents.filter(status=status)
    return render(request, 'monitoring/incident_list.html', {'incidents': incidents, 'severity': severity, 'status_filter': status})


@login_required
def incident_detail(request, pk):
    incident = get_object_or_404(Incident, pk=pk)
    return render(request, 'monitoring/incident_detail.html', {'incident': incident})


@login_required
def incident_create(request):
    if request.method == 'POST':
        form = IncidentForm(request.POST)
        if form.is_valid():
            incident = form.save(commit=False)
            incident.reported_by = request.user
            incident.save()
            messages.success(request, 'Incident berhasil dilaporkan!')
            return redirect('incident_list')
    else:
        form = IncidentForm()
    return render(request, 'monitoring/incident_form.html', {'form': form, 'title': 'Laporkan Incident'})


@login_required
def incident_edit(request, pk):
    incident = get_object_or_404(Incident, pk=pk)
    if request.method == 'POST':
        form = IncidentForm(request.POST, instance=incident)
        if form.is_valid():
            form.save()
            messages.success(request, 'Incident berhasil diperbarui!')
            return redirect('incident_detail', pk=pk)
    else:
        form = IncidentForm(instance=incident)
    return render(request, 'monitoring/incident_form.html', {'form': form, 'title': 'Edit Incident', 'incident': incident})


@login_required
def incident_resolve(request, pk):
    incident = get_object_or_404(Incident, pk=pk)
    if request.method == 'POST':
        resolution = request.POST.get('resolution', '')
        incident.status = 'resolved'
        incident.resolution = resolution
        incident.resolved_at = timezone.now()
        incident.save()
        messages.success(request, 'Incident berhasil diselesaikan!')
    return redirect('incident_detail', pk=pk)


# ---- ALERT VIEWS ----
@login_required
def alert_list(request):
    alerts = Alert.objects.select_related('server', 'acknowledged_by').order_by('-created_at')
    return render(request, 'monitoring/alert_list.html', {'alerts': alerts})


@login_required
def alert_create(request):
    if request.method == 'POST':
        form = AlertForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Alert berhasil dibuat!')
            return redirect('alert_list')
    else:
        form = AlertForm()
    return render(request, 'monitoring/alert_form.html', {'form': form, 'title': 'Buat Alert'})


@login_required
def alert_acknowledge(request, pk):
    alert = get_object_or_404(Alert, pk=pk)
    alert.status = 'acknowledged'
    alert.acknowledged_by = request.user
    alert.save()
    messages.success(request, 'Alert diakui!')
    return redirect('alert_list')


@login_required
def alert_resolve(request, pk):
    alert = get_object_or_404(Alert, pk=pk)
    alert.status = 'resolved'
    alert.resolved_at = timezone.now()
    alert.save()
    messages.success(request, 'Alert diselesaikan!')
    return redirect('alert_list')


# ---- ONCALL VIEWS ----
@login_required
def oncall_list(request):
    schedules = OnCallSchedule.objects.select_related('user').order_by('start_date')
    today = timezone.now().date()
    return render(request, 'monitoring/oncall_list.html', {'schedules': schedules, 'today': today})


@login_required
def oncall_create(request):
    if request.method == 'POST':
        form = OnCallForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Jadwal on-call berhasil ditambahkan!')
            return redirect('oncall_list')
    else:
        form = OnCallForm()
    return render(request, 'monitoring/oncall_form.html', {'form': form, 'title': 'Tambah Jadwal On-Call'})


@login_required
def oncall_delete(request, pk):
    schedule = get_object_or_404(OnCallSchedule, pk=pk)
    if request.method == 'POST':
        schedule.delete()
        messages.success(request, 'Jadwal on-call dihapus!')
        return redirect('oncall_list')
    return render(request, 'monitoring/confirm_delete.html', {'object': schedule, 'type': 'Jadwal On-Call'})


# ---- UPTIME LOG ----
@login_required
def uptime_log_add(request, server_pk):
    server = get_object_or_404(Server, pk=server_pk)
    if request.method == 'POST':
        form = UptimeLogForm(request.POST)
        if form.is_valid():
            log = form.save(commit=False)
            log.server = server
            log.save()
            server.status = log.status
            server.save()
            messages.success(request, 'Log uptime berhasil ditambahkan!')
    return redirect('server_detail', pk=server_pk)
