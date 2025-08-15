from django.db import models

class Employee(models.Model):
    """Represents an employee in the system."""
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    position = models.CharField(max_length=100)
    hire_date = models.DateField()

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Attendance(models.Model):
    """Represents an attendance record for an employee."""
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    check_in = models.DateTimeField()
    check_out = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.employee} - In: {self.check_in.strftime('%Y-%m-%d %H:%M')} - Out: {self.check_out.strftime('%Y-%m-%d %H:%M') if self.check_out else 'Not yet'}"
