from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Issue

def home(request):
    return render(request, 'home.html')

def dashboard(request):
    issues = Issue.objects.all()
    return render(request, 'dashboard.html', {'issues': issues})


@login_required
def report_issue(request):
    if request.method == "POST":
        Issue.objects.create(
            title=request.POST.get('title'),
            description=request.POST.get('description'),
            category=request.POST.get('category'),  
            location=request.POST.get('location'),
            image=request.FILES.get('image'),
            user=request.user,  
            status='Pending'
        )

        messages.success(request, "✅ Your issue was submitted successfully!") 

        return redirect('my_reports')

    return render(request, 'report_issue.html')


@login_required
def my_reports(request):
    issues = Issue.objects.filter(user=request.user)  
    return render(request, 'my_reports.html', {'issues': issues})


@login_required
def notifications(request):
    return render(request, 'notifications.html')
