from django.urls import path

# from crud_app.views import indexPage, addStudentPage
# from .views import indexPage, addStudentPage, studentListPage, deleteStudent, editStudent, learnOrmQueryPage
from .views import (
    indexPage,
    addStudentPage,
    studentListPage,
    deleteStudent,
    editStudent,
    learnOrmQueryPage
)



urlpatterns = [
    # path('index/', indexPage, name='index_page'),
    path('', indexPage, name='index_page'),
    path('addStudent/', addStudentPage, name='add_student'),
    path('studentList/', studentListPage, name='student_list'),
    path('deleteStudent/<int:sid>/', deleteStudent, name='delete_student'),
    path('editStudent/<int:sid>/', editStudent, name='edit_student'),
    path('learn-orm-query/', learnOrmQueryPage, name='learn_orm_query'),    
]
