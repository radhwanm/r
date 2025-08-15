from django.contrib import admin
from .models import Employee, Attendance

class AttendanceAdmin(admin.ModelAdmin):
    list_display = ('employee', 'check_in', 'check_out')
    list_filter = ('employee', 'check_in')

admin.site.register(Employee)
admin.site.register(Attendance, AttendanceAdmin)
