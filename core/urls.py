from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('contact/', views.contact, name='contact'),
    path('create/', views.create_resume, name='create_resume'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('resume/<int:pk>/', views.resume_detail, name='resume_detail'),
    path('resume/<int:pk>/add-experience/', views.add_experience, name='add_experience'),
    path('resume/<int:pk>/generate-ai/', views.generate_ai_summary_view, name='generate_ai'),
    path('accounts/', include('django.contrib.auth.urls')),
    path('resume/<int:pk>/preview/', views.resume_preview, name='resume_preview'),
    path('resume/<int:pk>/add-education/', views.add_education, name='add_education'),
    path('resume/<int:pk>/add-skill/', views.add_skill, name='add_skill'),
    path('resume/<int:pk>/edit/', views.edit_resume, name='edit_resume'),
]
