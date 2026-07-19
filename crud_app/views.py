from django.shortcuts import render, redirect

# from crud_app.models import Student
from .models import Student

from django.contrib import messages

from django.urls import reverse
from django.contrib.auth.decorators import login_required

from django.db.models import Q



# Create your views here.

def indexPage(request):
    return render(request, "main/Index.html")

"""
def addStudentPage(request):
    if request.method == "POST":
        #receive form data  [i.e. data is received in the form of dictionary]
        data = request.POST
        #receive individual data
        # fn = data.get("firstName")
        fn = data["firstName"]
        ln = data["lastName"]
        em = data["email"]-
        age = data["age"]
        bio = data["bio"]

        #check email already exits or not
        if Student.objects.filter(email=em).exists():
            messages.error(request, "Email already exists")
            return redirect('add_student')
       
        #create student and save into databasestudent = Student(first_name=fn, last_name=ln,email=em, age=age, bio=bio)
        student = Student(first_name=fn, last_name=ln, email=em, age=age, bio=bio)
        student.save()
        messages.success(request, "Student Register successfully")
        return redirect('add_student')      #name ='add_student' waal ho


    return render(request, "main/AddStudent.html")
"""



# @login_required(login_url='login_page')
def addStudentPage(request):
    if request.method == "POST":
        #receive form data  [i.e. data is received in the form of dictionary]
        data = request.POST
        #receive individual data
        # fn = data.get("firstName")
        fn = data["firstName"]
        ln = data["lastName"]
        em = data["email"]
        age = data["age"]
        bio = data["bio"]
        phone = data["phoneNumber"]
        gen = data["gender"]
        sub = data["subject"]

        #receive media files[i.e. fiels recevied in the form of dictionary]
        media_file = request.FILES
        #now receive individual media file
        # pro_pic = media_file["profilePic"]
        pro_pic = media_file.get("profilePic")


        #check email already exits or not
        if Student.objects.filter(email=em).exists():
            messages.error(request, "Email already exists")
            return redirect('add_student')
       
        
        #create and save student in one line
        Student.objects.create(first_name=fn, last_name=ln, email=em, age=age, bio=bio, phone_number=phone, gender=gen, subjects=sub, profile_picture=pro_pic)
        messages.success(request, "Student Register successfully")
        return redirect('add_student')      #name ='add_student' waal ho


    return render(request, "main/AddStudent.html")




# @login_required(login_url='login_page')
def studentListPage(request):
    #receive "searched" parameter from url
    # url_parameters = request.GET        #this is dictionary
    # search = url_parameters.get('searched')
    # #in one line
    search = request.GET.get('searched')

    if search:
        #search gareko data
        # students = Student.objects.filter(first_name=search)
        # students = Student.objects.filter(first_name__iexact=search)
        students = Student.objects.filter(Q(first_name__iexact=search)|Q(last_name__iexact=search)|Q(email=search)|Q(gender__iexact=search))

    else:
       #all data
       students = Student.objects.all() #fetch(get) all data from database
    
    return render(request, "main/ListStudent.html", {"sList":students})   #{"key":value}==> dictionary(contextDictionary)


@login_required(login_url='login_page')
def deleteStudent(request, sid):   #eg: sid =1
    # student = Student.objects.get(id=1)
    student = Student.objects.get(id=sid)       #get(fetch) student using this sid from database
    student.delete()        #delete student
    messages.success(request, "Student deleted successfully")
    return redirect('student_list')



@login_required(login_url='login_page')
def editStudent(request, sid):      #eg: 1
    #find(get) student using this sid from database
    student = Student.objects.get(id=sid)

    if request.method == "POST":
        #receive form data[i.e. data is recieved in the form of dictionary]
        data = request.POST
        #receive individual data
        fn = data["firstName"]
        ln = data["lastName"]
        em = data["email"]
        age = data["age"]
        bio = data["bio"]
        phone = data["phoneNumber"]
        gen = data["gender"]
        sub = data["subject"]

        #receive media files[i.e. fiels recevied in the form of dictionary]
        media_file = request.FILES
        #now receive individual media file
        # pro_pic = media_file["profilePic"]
        pro_pic = media_file.get("profilePic")


        #check email already exist or not
        if Student.objects.filter(email=em).exclude(id=sid).exists():
            messages.error(request, "Email already exists")
            # return redirect('edit_student')       #errror because we also send id in url
            # return redirect(reverse('edit_student', args=[sid])) #or
            # return redirect(reverse('edit_student', args=[student.id])) #or
            # return redirect(reverse('edit_student', kwargs={'sid': sid}))  #or
            # return redirect('edit_student', sid=sid)    #or
            return redirect('edit_student', sid)  
        
       
       
        #check phone already exist or not
        if Student.objects.filter(phone_number=phone).exclude(id=sid).exists():
            messages.error(request, "Phone Number already exists")
            # return redirect('edit_student')       #errror because we also send id in url
            # return redirect(reverse('edit_student', args=[sid])) #or
            # return redirect(reverse('edit_student', args=[student.id])) #or
            # return redirect(reverse('edit_student', kwargs={'sid': student.id}))  #or
            # return redirect('edit_student', sid=sid)    #or
            return redirect('edit_student', sid)  



        #set student database data with form data,  Then save student into database
        student.first_name = fn
        student.last_name = ln
        student.email = em
        student.age = age
        student.bio = bio
        student.phone_number = phone
        student.gender = gen
        student.subjects = sub
        if pro_pic:     #or if pro_pic is not None:       #if True vanna khojeko
            student.profile_picture = pro_pic


        
        student.save()      #save into database
        messages.success(request, "Student updated successfully")
        return redirect('student_list')

        

    return render(request, "main/EditStudent.html", {"stud": student})


"""
def editStudent(request, sid):      #eg: 1
    #find(get) student using this sid from database
    student = Student.objects.get(id=sid)

    if request.method == "POST":
        #receive form data[i.e. data is recieved in the form of dictionary]
        data = request.POST
        #receive individual data
        fn = data["firstName"]
        ln = data["lastName"]
        em = data["email"]
        age = data["age"]
        bio = data["bio"]
        phone = data["phoneNumber"]
        gen = data["gender"]
        sub = data["subject"]

        #check email already exist or not
        if Student.objects.filter(email=em).exclude(id=sid).exists():
            messages.error(request, "Email already exists")
            # return redirect('edit_student')       #errror because we also send id in url
            # return redirect(reverse('edit_student', args=[sid])) #or
            # return redirect(reverse('edit_student', args=[student.id])) #or
            # return redirect(reverse('edit_student', kwargs={'sid': sid}))  #or
            # return redirect('edit_student', sid=sid)    #or
            return redirect('edit_student', sid)  
        
       
       
        #check phone already exist or not
        if Student.objects.filter(phone_number=phone).exclude(id=sid).exists():
            messages.error(request, "Phone Number already exists")
            # return redirect('edit_student')       #errror because we also send id in url
            # return redirect(reverse('edit_student', args=[sid])) #or
            # return redirect(reverse('edit_student', args=[student.id])) #or
            # return redirect(reverse('edit_student', kwargs={'sid': student.id}))  #or
            # return redirect('edit_student', sid=sid)    #or
            return redirect('edit_student', sid)  
        
       
    
        #in one line
        Student.objects.filter(id=sid).update(first_name=fn, last_name=ln, email=em, age=age, bio=bio, phone_number=phone, gender=gen, subjects=sub)
        
        messages.success(request, "Student updated successfully")
        return redirect('student_list')

        

    return render(request, "main/EditStudent.html", {"stud": student})
"""


def learnOrmQueryPage(request):
    # students = Student.objects.all()        #fetch all students from database
    # students = Student.objects.count()
    # students = Student.objects.filter(first_name="Manoj")
    # students = Student.objects.filter(first_name="dkdkdkkddkd")  #does not gives error if not found

    #get()
    # student = Student.objects.get(id=1)
    # student = Student.objects.get(first_name="Manoj") 

    #create()
    # Student.objects.create(first_name="Arjun", last_name="Chaudary", email="arjun@gmail.com", age=20, phone_number="9813485111", gender="male", bio="This is Arjun", subjects="java")

    #update()
    # Student.objects.filter(id=2).update(first_name="Arjun", last_name="Bhatta", email="aj@gmail.com", age=20, phone_number="9813485333", gender="male", bio="This is Arjun", subjects="java")
    

    #delete() : find(get) data(student) and delete
    # student = Student.objects.get(id=3)
    # student.delete()

    #in one line
    # Student.objects.get(id=4).delete()

    #first() and last()
    # student = Student.objects.first()
    # student = Student.objects.last()

    #latest() and earliest()
    # student = Student.objects.latest('first_name')
    # student = Student.objects.latest('last_name')
    # student = Student.objects.earliest('first_name')


    #order_by(): using for ordering
    # students = Student.objects.all().order_by('id')  #sort in accending order
    # students = Student.objects.all().order_by('-id')  #sort in descending order

    # students = Student.objects.all().order_by('first_name')  #sort in accending order
    # students = Student.objects.all().order_by('-first_name')  #sort in descending order

    #================================== Important ========================================================

    #filter():  lookup/search
    # students = Student.objects.filter(first_name="Manoj")
    # students = Student.objects.filter(first_name="dkdkdkkddkd")  #does not gives error if not found

    # students = Student.objects.filter(first_name="Manoj", last_name="Khatri")

    # students = Student.objects.filter(gender= "male")

    #exact(), iexact(): use double underscore
    # students = Student.objects.filter(first_name="Manoj")
    # students = Student.objects.filter(first_name__exact="Manoj")
    # students = Student.objects.filter(first_name__iexact="Manoj")  #i ==> ignore upper(capital) letter and lower letter

    #gt, gte, lt, lte
    # students = Student.objects.filter(age__gt=20)  #gt==> greater than
    # students = Student.objects.filter(age__gte=20)  #gt==> greater than or equal to

    # students = Student.objects.filter(age__lt=20)  #gt==> greater than
    # students = Student.objects.filter(age__lte=20)  #gt==> greater than or equal to


    #contains(), icontains()
    # students = Student.objects.filter(first_name__contains="a")   #i ==> ignore upper and lower case
    students = Student.objects.filter(first_name__icontains="a")


    #range()
    # students = Student.objects.filter(age__range=(20, 80))   #note: include start value also


    #exclude():
    # students = Student.objects.exclude(id=1)
    #filter()+exclude()
    # students = Student.objects.filter(email="manoj@gmail.com").exclude(id=1)




    print("================================================")
    print(students)
    # print(student)

    #more data==> use loop
    for s in students:
        print(s.id)
        print(s.first_name)
        print(s.last_name)
        print(s.email)
        print(s.age)
        print(s.gender)
        print("-------------------------------")
    print("================================================")
    


    return render(request, "main/LearnOrmQuery.html")