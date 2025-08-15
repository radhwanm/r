from django.urls import path
from . import views

app_name = 'employees'

urlpatterns = [
    path('<int:employee_id>/check-in/', views.check_in, name='check_in'),
    path('<int:employee_id>/check-out/', views.check_out, name='check_out'),
]
