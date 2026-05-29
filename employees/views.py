from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .permissions import IsManagerOrReadOnly
from .serializers import EmployeeSerializer

from django.contrib.auth import get_user_model
User = get_user_model()

class BaseEmployeeAPIView:
    queryset = User.objects.filter(role='Employee').order_by('emp_id')
    serializer_class = EmployeeSerializer

class BaseEmployeeDetailAPIView(BaseEmployeeAPIView):
    lookup_field = 'emp_id'

#List
class EmployeeListAPIView(BaseEmployeeAPIView, generics.ListAPIView):
    permission_classes = [IsAuthenticated]

class EmployeeCreateAPIView(BaseEmployeeAPIView, generics.CreateAPIView):
    permission_classes = [IsAuthenticated, IsManagerOrReadOnly]
    def perform_create(self, serializer):
        data = serializer.validated_data
        password = data.pop('password')
        User.objects.create_user(role='Employee', password=password, **data)

class EmployeeDetailAPIView(BaseEmployeeDetailAPIView, generics.RetrieveAPIView):
    permission_classes = [IsAuthenticated]

class EmployeeUpdateAPIView(BaseEmployeeDetailAPIView, generics.UpdateAPIView):
    permission_classes = [IsAuthenticated, IsManagerOrReadOnly]

class EmployeeDeleteAPIView(BaseEmployeeDetailAPIView, generics.DestroyAPIView):
    permission_classes = [IsAuthenticated, IsManagerOrReadOnly]