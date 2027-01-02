from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.core.exceptions import PermissionDenied
from django.shortcuts import render, redirect


def is_teacher(user):
    return user.groups.filter(name='Teacher').exists()


def home(request):
    return render(request, 'accounts/home.html')


def register_page(request):
    form = UserCreationForm(request.POST or None)
    for field in form.fields.values():
        field.help_text = ''  # hide the guides; error messages still show
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('login')
    return render(request, 'accounts/register.html', {'form': form})


@login_required
def dashboard(request):
    return redirect('teacher' if is_teacher(request.user) else 'student')


@login_required
def teacher_page(request):
    if not is_teacher(request.user):
        raise PermissionDenied
    return render(request, 'accounts/teacher.html')


@login_required
def student_page(request):
    if is_teacher(request.user):
        raise PermissionDenied
    return render(request, 'accounts/student.html')
