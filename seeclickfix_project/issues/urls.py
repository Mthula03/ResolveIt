from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('report/', views.report_issue, name='report_issue'),
    path('my_reports/', views.my_reports, name='my_reports'), 
    path('notifications/', views.notifications, name='notifications'),

]