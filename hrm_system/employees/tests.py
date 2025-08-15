from django.test import TestCase
from .models import Employee
import datetime

class EmployeeModelTest(TestCase):
    """Test case for the Employee model."""

    def setUp(self):
        """Set up a new employee for testing."""
        Employee.objects.create(
            first_name="Test",
            last_name="Employee",
            email="test@example.com",
            position="Tester",
            hire_date=datetime.date(2023, 1, 1)
        )

    def test_employee_str_representation(self):
        """Test the string representation of the Employee model."""
        employee = Employee.objects.get(email="test@example.com")
        self.assertEqual(str(employee), "Test Employee")


from django.urls import reverse

class AttendanceViewTest(TestCase):
    """Test case for the attendance views."""

    def setUp(self):
        """Set up a new employee for testing."""
        self.employee = Employee.objects.create(
            first_name="View",
            last_name="Tester",
            email="viewtester@example.com",
            position="View Tester",
            hire_date=datetime.date(2023, 1, 1)
        )

    def test_check_in_view(self):
        """Test the check-in view."""
        response = self.client.get(reverse('employees:check_in', args=[self.employee.id]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "checked in successfully")

        # Test checking in again
        response = self.client.get(reverse('employees:check_in', args=[self.employee.id]))
        self.assertEqual(response.status_code, 400)
        self.assertContains(response, "is already checked in")

    def test_check_out_view(self):
        """Test the check-out view."""
        # First, check in
        self.client.get(reverse('employees:check_in', args=[self.employee.id]))

        # Then, check out
        response = self.client.get(reverse('employees:check_out', args=[self.employee.id]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "checked out successfully")

        # Test checking out again
        response = self.client.get(reverse('employees:check_out', args=[self.employee.id]))
        self.assertEqual(response.status_code, 400)
        self.assertContains(response, "No open check-in record")
