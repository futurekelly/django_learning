from django.shortcuts import render,redirect
from .models import Student


#def hello(request):
   # return render(request, 'hello.html')


def student(request):
    if request.method=='POST':
         fist_name=request.POST.get('first_name')
         last_name=request.POST.get('last_name')
         age=request.POST.get('age')
         username=request.POST.get('username')
         password=request.POST.get('password')
         
         student=Student(
              first_name=fist_name,
              last_name=last_name,
              age=age,
              username=username,
              password=password
              )
         student.save()
         
         return redirect('login') 
    return render (request,'student.html')



def login(request):
    if request.method=='POST':
            username=request.POST.get('username')
            password=request.POST.get('password')

            student=Student.objects.filter(username=username)
            if student: 
                 return redirect('dashboard')
            else:
                 return redirect('login')

    return render(request,'login.html')

def dashboard(request):
    return render(request,'dashboard.html')
         

         
      

# Create your views here.
