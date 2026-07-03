from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),

    # Server
    path('servers/', views.server_list, name='server_list'),
    path('servers/tambah/', views.server_create, name='server_create'),
    path('servers/<int:pk>/', views.server_detail, name='server_detail'),
    path('servers/<int:pk>/edit/', views.server_edit, name='server_edit'),
    path('servers/<int:pk>/hapus/', views.server_delete, name='server_delete'),
    path('servers/<int:pk>/status/', views.update_server_status, name='update_server_status'),
    path('servers/<int:server_pk>/log/', views.uptime_log_add, name='uptime_log_add'),

    # Incident
    path('incidents/', views.incident_list, name='incident_list'),
    path('incidents/buat/', views.incident_create, name='incident_create'),
    path('incidents/<int:pk>/', views.incident_detail, name='incident_detail'),
    path('incidents/<int:pk>/edit/', views.incident_edit, name='incident_edit'),
    path('incidents/<int:pk>/resolve/', views.incident_resolve, name='incident_resolve'),

    # Alert
    path('alerts/', views.alert_list, name='alert_list'),
    path('alerts/buat/', views.alert_create, name='alert_create'),
    path('alerts/<int:pk>/acknowledge/', views.alert_acknowledge, name='alert_acknowledge'),
    path('alerts/<int:pk>/resolve/', views.alert_resolve, name='alert_resolve'),

    # On-Call
    path('oncall/', views.oncall_list, name='oncall_list'),
    path('oncall/tambah/', views.oncall_create, name='oncall_create'),
    path('oncall/<int:pk>/hapus/', views.oncall_delete, name='oncall_delete'),
]
