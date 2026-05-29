from django.urls import path
from .views import (
    EmployeeListAPIView,
    EmployeeCreateAPIView,
    EmployeeDetailAPIView,
    EmployeeUpdateAPIView,
    EmployeeDeleteAPIView,
)

urlpatterns = [
    path('employees/', EmployeeListAPIView.as_view(), name='employee-list'),
    path('employees/create/', EmployeeCreateAPIView.as_view(), name='employee-create'),
    path('employees/<str:emp_id>/', EmployeeDetailAPIView.as_view(), name='employee-detail'),
    path('employees/<str:emp_id>/update/', EmployeeUpdateAPIView.as_view(), name='employee-update'),
    path('employees/<str:emp_id>/delete/', EmployeeDeleteAPIView.as_view(), name='employee-delete'),
]