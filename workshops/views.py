
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator

from .forms import SignupForm, ProfileForm, WorkshopForm
from .models import Profile, Workshop


def home(request):
    return render(request, 'workshops/home.html')


def signup_view(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            Profile.objects.get_or_create(user=user)
            messages.success(request, 'Registration successful! Please login.')
            return redirect('login')
    else:
        form = SignupForm()

    return render(request, 'workshops/signup.html', {'form': form})


def login_view(request):
    error = None

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('profile')
        else:
            error = 'Invalid username or password! Please check your details.'

    return render(request, 'workshops/login.html', {'error': error})


def logout_view(request):
    logout(request)
    messages.success(request, 'You have logged out successfully!')
    return redirect('home')


@login_required
def profile_view(request):
    profile, created = Profile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        form = ProfileForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if form.is_valid():
            form.save()
            messages.success(request, 'Profile picture updated!')
            return redirect('profile')
    else:
        form = ProfileForm(instance=profile)

    return render(request, 'workshops/profile.html', {
        'form': form,
        'profile': profile
    })


def workshop_list(request):
    workshops = Workshop.objects.all().order_by(
        'session_date', 'start_time'
    )

    paginator = Paginator(workshops, 2)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'workshops/workshop_list.html', {
        'page_obj': page_obj
    })


@login_required
def add_workshop(request):
    if request.method == 'POST':
        form = WorkshopForm(request.POST)

        if form.is_valid():
            workshop = form.save(commit=False)
            workshop.created_by = request.user
            workshop.save()
            messages.success(request, 'Workshop added successfully!')
            return redirect('workshop_list')
    else:
        form = WorkshopForm()

    return render(request, 'workshops/add_workshop.html', {
        'form': form
    })


@login_required
def edit_workshop(request, pk):
    workshop = get_object_or_404(
        Workshop, pk=pk, created_by=request.user
    )

    if request.method == 'POST':
        form = WorkshopForm(request.POST, instance=workshop)

        if form.is_valid():
            form.save()
            messages.success(request, 'Workshop updated successfully!')
            return redirect('workshop_list')
    else:
        form = WorkshopForm(instance=workshop)

    return render(request, 'workshops/edit_workshop.html', {
        'form': form,
        'workshop': workshop
    })


@login_required
def delete_workshop(request, pk):
    workshop = get_object_or_404(
        Workshop, pk=pk, created_by=request.user
    )

    if request.method == 'POST':
        workshop.delete()
        messages.success(request, 'Workshop deleted successfully!')
        return redirect('workshop_list')

    return render(request, 'workshops/delete_workshop.html', {
        'workshop': workshop
    })
