from django.db import models

# Create your models here.
class College(models.Model):
    name=models.CharField(max_length=20)
    address=models.CharField(max_length=30)
    Phone_num=models.IntegerField()
    course=models.ForeignKey('Course',on_delete=models.CASCADE)
    
    def __str__(self):
        return self.name
class Course(models.Model):
    name=models.CharField(max_length=20)
    Course_fees=models.IntegerField()
    description=models.TextField()
    
    def __str__(self) :
        return self.name