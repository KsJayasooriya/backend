from django.contrib import admin
from .models import Report, ReportCategory

@admin.register(ReportCategory)
class ReportCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')

@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ('subject', 'user', 'category', 'sub_category', 'address', 'status', 'created_at')
    list_filter = ('status', 'category', 'sub_category')
    search_fields = ('subject', 'description', 'address')
