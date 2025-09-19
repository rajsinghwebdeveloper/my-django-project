from rest_framework import viewsets
from .models import student
from .serializers import StudentSerializer


class StudentViewSet(viewsets.ModelViewSet):
    queryset=student.objects.all()
    serializer_class=StudentSerializer


# Create your views here.
