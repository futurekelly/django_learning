from django.shortcuts import render, redirect
from .models import Student
from django.contrib import messages


#def hello(request):
   # return render(request, 'hello.html')


def student(request):
    
    if request.method=='POST':
          first_name = request.POST.get('first_name')
          last_name = request.POST.get('last_name')
          age = request.POST.get('age')
          username = request.POST.get('username')
          password = request.POST.get('password')
          confirm_password = request.POST.get('confirm_password')

          # Basic validations
          if password != confirm_password:
               messages.error(request, 'Passwords do not match.')
               return render(request, 'student.html')

          if len(password) < 8:
               messages.error(request, 'Password must be at least 8 characters long.')
               return render(request, 'student.html')

          if Student.objects.filter(username=username).exists():
               messages.error(request, 'Username is already taken. Please choose another.')
               return render(request, 'student.html')

          # Create student record (note: passwords are stored in plain text in this model)
          student = Student.objects.create(
               first_name=first_name,
               last_name=last_name,
               age=age or 0,
               username=username,
               password=password
          )

          messages.success(request, 'Registration successful. Please log in.')
          return redirect('login')

    return render(request, 'student.html')



def login(request):
    if request.method=='POST':
            username=request.POST.get('username')
            password=request.POST.get('password')


            #njia nyingne ni hii hap chin ya ku verify password na username

          #  student=Student.objects.filter(username=username)
           # student=student.filter(password=password).first()
                                                                           
               # Authenticate against the Student model (simple plain-text check)
            student_obj = Student.objects.filter(username=username, password=password).first()

            if student_obj:
               messages.success(request, f"Welcome, {student_obj.first_name}!")
               return redirect('dashboard')
            else:    
               messages.error(request, 'Invalid username or password.')
               return render(request, 'login.html')

    return render(request,'login.html')

def dashboard(request):
    return render(request,'dashboard.html')
         

         
      

# Create your views here.
