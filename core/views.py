from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import ResumeForm, ContactForm, ExperienceForm, EducationForm, SkillForm
from .models import Resume, ContactMessage, Experience, Education, Skill
from .ai_service import generate_summary


def index(request):
    total_resumes = Resume.objects.count()
    context = {
        'count_resumes': total_resumes,
    }
    return render(request, 'core/index.html', context)


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form = ContactForm()

    context = {'form': form}
    return render(request, 'core/contact.html', context)


@login_required
def resume_preview(request, pk):
    resume = get_object_or_404(Resume, pk=pk, user=request.user)
    experiences = resume.experience_set.all()
    educations = resume.education_set.all()
    skills = resume.skill_set.all()
    context = {
        'resume': resume,
        'experiences': experiences,
        'educations': educations,
        'skills': skills,
    }
    return render(request, 'core/resume_preview.html', context)


@login_required
def create_resume(request):
    if request.method == 'POST':
        # ДОБАВИЛИ request.FILES вот сюда:
        form = ResumeForm(request.POST, request.FILES)
        if form.is_valid():
            new_resume = form.save(commit=False)
            new_resume.user = request.user
            new_resume.save()
            return redirect('dashboard')
    else:
        form = ResumeForm()
    context = {'form': form}
    return render(request, 'core/create_resume.html', context)

@login_required
def edit_resume(request, pk):
    resume = get_object_or_404(Resume, pk=pk, user=request.user)
    if request.method == 'POST':
        # ДОБАВИЛИ request.FILES вот сюда:
        form = ResumeForm(request.POST, request.FILES, instance=resume)
        if form.is_valid():
            form.save()
            return redirect('resume_detail', pk=resume.pk)
    else:
        form = ResumeForm(instance=resume)
    return render(request, 'core/create_resume.html', {'form': form, 'edit': True})


@login_required
def dashboard(request):
    user_resumes = Resume.objects.filter(user=request.user)
    context = {'resumes': user_resumes}
    return render(request, 'core/dashboard.html', context)


@login_required
def resume_detail(request, pk):
    resume = get_object_or_404(Resume, pk=pk, user=request.user)
    context = {'resume': resume}
    return render(request, 'core/resume_detail.html', context)


@login_required
def add_experience(request, pk):
    resume = get_object_or_404(Resume, pk=pk, user=request.user)
    if request.method == 'POST':
        form = ExperienceForm(request.POST)
        if form.is_valid():
            experience = form.save(commit=False)
            experience.resume = resume
            experience.save()
            return redirect('resume_detail', pk=resume.pk)
    else:
        form = ExperienceForm()

    context = {
        'form': form,
        'resume': resume
    }
    return render(request, 'core/add_experience.html', context)


@login_required
def generate_ai_summary_view(request, pk):
    resume = get_object_or_404(Resume, pk=pk, user=request.user)

    # Собираем опыт работы
    experiences = resume.experience_set.all()
    exp_text = ""
    for exp in experiences:
        exp_text += f"- {exp.position} at {exp.company_name} ({exp.start_date} - {exp.end_date}). {exp.description}\n"

    # Собираем образование для контекста
    educations = resume.education_set.all()
    edu_text = ""
    for edu in educations:
        edu_text += f"- {edu.degree} at {edu.institution}\n"

    # Формируем четкий запрос БЕЗ использования внутреннего имени проекта
    full_name = f"{resume.first_name} {resume.last_name}"
    prompt = (
        f"You are a professional IT Recruiter. Write a short, strong, and highly professional summary "
        f"(About Me section) for {full_name}. Here is their background:\n"
        f"Work Experience:\n{exp_text}\n"
        f"Education:\n{edu_text}\n"
        f"Please write the response strictly in English, in plain text, WITHOUT any stars or markdown."
    )

    ai_text = generate_summary(prompt)
    resume.about = ai_text
    resume.save()

    return redirect('resume_detail', pk=resume.pk)


@login_required
def add_education(request, pk):
    resume = get_object_or_404(Resume, pk=pk, user=request.user)
    if request.method == 'POST':
        form = EducationForm(request.POST)
        if form.is_valid():
            education = form.save(commit=False)
            education.resume = resume
            education.save()
            return redirect('resume_detail', pk=resume.pk)
    else:
        form = EducationForm()
    return render(request, 'core/add_education.html', {'form': form, 'resume': resume})


@login_required
def add_skill(request, pk):
    resume = get_object_or_404(Resume, pk=pk, user=request.user)
    if request.method == 'POST':
        form = SkillForm(request.POST)
        if form.is_valid():
            skill = form.save(commit=False)
            skill.resume = resume
            skill.save()
            return redirect('resume_detail', pk=resume.pk)
    else:
        form = SkillForm()
    return render(request, 'core/add_skill.html', {'form': form, 'resume': resume})