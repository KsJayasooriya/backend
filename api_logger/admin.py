from django.contrib import admin
from .models import APILog

@admin.register(APILog)
class APILogAdmin(admin.ModelAdmin):
    list_display = ('method', 'endpoint', 'response_status', 'user', 'execution_time_ms', 'timestamp')
    list_filter = ('method', 'response_status', 'timestamp')
    search_fields = ('endpoint', 'request_body', 'response_body')
    readonly_fields = ('user', 'endpoint', 'method', 'request_headers', 'request_body', 'response_status', 'response_body', 'ip_address', 'timestamp', 'execution_time_ms')

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False
