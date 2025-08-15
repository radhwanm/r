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
