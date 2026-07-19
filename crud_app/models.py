from django.db import models

from phonenumber_field.modelfields import PhoneNumberField


gender_fields = [
    ("male", "Male"),
    ("female", "Female"),
    ("others", "Others")
]


subject_fileds = [
    ("java", "Java"),
    ("python", "Python"),
    ("mern", "Mern"),
    ("react js", "React Js")
]

# Create your models here.

class Student(models.Model):
    # first_name = models.CharField(max_length=255, null=False, blank=False)  #Note:By default==>  null=False, blank=False 
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=200)
    email = models.EmailField(unique=True)
    age = models.IntegerField()
    bio = models.TextField()
    phone_number = PhoneNumberField(region='NP', unique=True)
    gender = models.CharField(max_length=6, choices=gender_fields)
    subjects = models.CharField(max_length=100, choices=subject_fileds, default="java")
    profile_picture = models.ImageField(upload_to='profile/',null=True, blank=True)  #not[i.e. not required]
    
    
    created_at = models.DateTimeField(auto_now_add=True)        #auto add hunxa
    updated_at = models.DateTimeField(auto_now=True)           #auto add hunxa 



    class Meta:
        db_table = 'student'

    
    def __str__(self):
        # return self.first_name
        return f"{self.first_name} {self.last_name} {self.email}"
       





    #In terminal:[always do (remember)]:
    # python manage.py makemigrations
    #python manage.py migrate



class Employee(models.Model):
    # first_name = models.CharField(max_length=255, null=False, blank=False)  #Note:By default==>  null=False, blank=False 
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=200)
    email = models.EmailField(unique=True)
    age = models.IntegerField()
    bio = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)        #auto add hunxa
    updated_at = models.DateTimeField(auto_now=True)           #auto add hunxa 

    class Meta:
        db_table = 'employee'

