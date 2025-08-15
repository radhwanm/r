from django.http import HttpResponse, HttpResponseBadRequest
from django.shortcuts import get_object_or_404
from django.utils import timezone
from .models import Employee, Attendance

def check_in(request, employee_id):
    """Checks in an employee."""
    employee = get_object_or_404(Employee, pk=employee_id)

    # Check if there is an open attendance record
    open_attendance = Attendance.objects.filter(employee=employee, check_out__isnull=True).exists()
    if open_attendance:
        return HttpResponseBadRequest(f"Employee {employee} is already checked in.")

    Attendance.objects.create(employee=employee, check_in=timezone.now())
    return HttpResponse(f"Employee {employee} checked in successfully.")

def check_out(request, employee_id):
    """Checks out an employee."""
    employee = get_object_or_404(Employee, pk=employee_id)

    try:
        # Find the last open attendance record
        attendance = Attendance.objects.filter(employee=employee, check_out__isnull=True).latest('check_in')
        attendance.check_out = timezone.now()
        attendance.save()
        return HttpResponse(f"Employee {employee} checked out successfully.")
    except Attendance.DoesNotExist:
        return HttpResponseBadRequest(f"No open check-in record found for employee {employee}.")
