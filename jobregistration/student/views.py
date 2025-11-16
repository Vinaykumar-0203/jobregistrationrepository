from django.shortcuts import render, redirect
from student.forms import StudentForm
from student.models import Student

def job(request):
    students = Student.objects.all()
    return render(request, 'show.html', {'students': students})

def register(request):
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('job')   
        #else:
        #    print(form.errors)      
    else:
        form = StudentForm()
    return render(request, 'index.html', {'form': form})