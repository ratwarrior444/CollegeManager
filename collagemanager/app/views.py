from django.shortcuts import render
from .models import College,Course
from .serializer import CollegeSerializer,CourseSerializer
# Create your views here.
from rest_framework import viewsets

class CollegeViewSet(viewsets.ModelViewSet):
    queryset=College.objects.all()
    serializer_class=CollegeSerializer
    permission_classes=[]
    
class CourseViewSet(viewsets.ModelViewSet):
    queryset=Course.objects.all()
    serializer_class=CourseSerializer
    permission_classes=[]