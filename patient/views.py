from django.shortcuts import render, get_object_or_404, redirect
from .models import Patient
from .forms import PatientForm, RegisterForm, EmailLoginForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout


def home_view(request):
    return render(request, "home.html")  # match the template folder



#egister login
def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = RegisterForm()

    return render(request, "register.html", {"form": form})


#Login
from django.contrib.auth import login

def login_view(request):
    if request.method == "POST":
        form = EmailLoginForm(request.POST)
        if form.is_valid():
            user = form.cleaned_data["user"]
            login(request, user)
            return redirect("patient_list")
    else:
        form = EmailLoginForm()

    return render(request, "login.html", {"form": form})


def logout_view(request):
    logout(request)
    return redirect("login")


#List Patient
@login_required
def patient_list(request):
    patients = Patient.objects.all()
    return render(request, "patient_list.html", {"patients": patients})


#Create user
@login_required
def patient_create(request):
    if request.method == "POST":
        form = PatientForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("patient_list")
    else:
        form = PatientForm()
    return render(request, "patient_form.html", {"form": form})


#Update Patient
@login_required
def patient_update(request, pk):
    patient = get_object_or_404(Patient, pk=pk)

    if request.method == "POST":
        form = PatientForm(request.POST, instance=patient)
        if form.is_valid():
            form.save()
            return redirect("patient_list")
    else:
        form = PatientForm(instance=patient)

    return render(request, "patient_form.html", {"form": form})


#delete user
@login_required
def patient_delete(request, pk):
    patient = get_object_or_404(Patient, pk=pk)

    if request.method == "POST":
        patient.delete()
        return redirect("patient_list")

    return render(request, "patient_confirm_delete.html", {"patient": patient})


