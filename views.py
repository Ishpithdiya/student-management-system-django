from django.shortcuts import render, redirect
from .forms import StudentForm
from .models import Student

def home(request):

    if request.method == 'POST':
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('/')

    else:
        form = StudentForm()

    students = Student.objects.all()

    return render(
        request,
        'home.html',
        {
            'form': form,
            'students': students
        }
    )

from django.shortcuts import get_object_or_404

def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('/')

def update_student(request, id):

    student = Student.objects.get(id=id)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)

        if form.is_valid():
            form.save()
            return redirect('/')

    else:
        form = StudentForm(instance=student)

    return render(
        request,
        'update.html',
        {'form': form}
    )