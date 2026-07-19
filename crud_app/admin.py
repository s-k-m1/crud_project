from django.contrib import admin

from .models import Student

# Register your models here.
# admin.site.register(Student)  #method-1


#method-2
@admin.register(Student)
class StudentModelStudent(admin.ModelAdmin):
    list_display = ["id", "first_name", "last_name", "email", "age", "bio", "phone_number", "gender", "subjects"]
    # search_fields = ["first_name"]
    search_fields = ["id", "first_name", "last_name", "email"]
    # ordering = ["id"]
    ordering = ["first_name"]
