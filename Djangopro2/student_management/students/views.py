
from django.shortcuts import render, redirect
from .models import Student
from .forms import StudentForm

# For class-based views
from django.views.generic import ListView, DetailView


# Function-based view: Create Student
def student_create(request):

    if request.method == "POST":
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('student_list')

    else:
        form = StudentForm()

    return render(
        request,
        'student_form.html',  # Corrected spelling
        {'form': form}
    )


# Class-based view: Display Student List
class StudentListView(ListView):
    model = Student
    template_name = 'student_list.html'
    context_object_name = 'students'


# Class-based view: Display Student Details
class StudentDetailView(DetailView):
    model = Student
    template_name = 'student_detail.html'
