
from .views import CollegeViewSet,CourseViewSet
from rest_framework import routers
from django.urls import path,include

router = routers.DefaultRouter()
router.register(r'college',CollegeViewSet)
router.register(r'course',CourseViewSet)

urlpatterns=[
    
     path('', include(router.urls)),
    
]