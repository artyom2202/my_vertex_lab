from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.http import HttpResponseForbidden
from .models import Project, Feedback, Tag
from .forms import ProjectForm, FeedbackForm

def home_view(request):
    """Главная страница"""
    approved_projects = Project.objects.filter(status='approved').order_by('-created_at')[:6]
    return render(request, 'index.html', {'approved_projects': approved_projects})

@login_required
def dashboard_view(request):
    """Дашборд пользователя"""
    if request.user.is_employee:
        # Для сотрудников лаборатории - все проекты
        projects = Project.objects.all().order_by('-created_at')
        return render(request, 'lab/dashboard.html', {'projects': projects})
    else:
        # Для студентов - только их проекты
        projects = request.user.projects.all().order_by('-created_at')
        return render(request, 'projects/dashboard.html', {'projects': projects})

@login_required
def project_list_view(request):
    """Список проектов для студентов"""
    projects = request.user.projects.all().order_by('-created_at')
    return render(request, 'projects/project_list.html', {'projects': projects})

@login_required
def project_create_view(request):
    """Создание проекта"""
    if request.method == 'POST':
        form = ProjectForm(request.POST, request.FILES)
        if form.is_valid():
            project = form.save(commit=False)
            project.author = request.user
            project.save()
            form.save_m2m()  # Сохраняем ManyToMany связи
            messages.success(request, 'Проект успешно создан!')
            return redirect('project_detail', pk=project.pk)
    else:
        form = ProjectForm()
    
    return render(request, 'projects/project_form.html', {'form': form, 'title': 'Создать проект'})

@login_required
def project_update_view(request, pk):
    """Редактирование проекта"""
    project = get_object_or_404(Project, pk=pk)
    
    # Проверка прав доступа
    if project.author != request.user and not request.user.is_employee:
        return HttpResponseForbidden("У вас нет прав для редактирования этого проекта.")
    
    if request.method == 'POST':
        form = ProjectForm(request.POST, request.FILES, instance=project)
        if form.is_valid():
            form.save()
            messages.success(request, 'Проект успешно обновлен!')
            return redirect('project_detail', pk=project.pk)
    else:
        form = ProjectForm(instance=project)
    
    return render(request, 'projects/project_form.html', {
        'form': form, 
        'title': 'Редактировать проект',
        'project': project
    })

@login_required
def project_detail_view(request, pk):
    """Детали проекта"""
    project = get_object_or_404(Project, pk=pk)
    
    # Проверка прав доступа
    if project.author != request.user and not request.user.is_employee:
        return HttpResponseForbidden("У вас нет прав для просмотра этого проекта.")
    
    # Для студентов показываем только публичные комментарии
    if request.user.is_student:
        feedbacks = project.feedbacks.filter(is_public=True).order_by('-created_at')
    else:
        feedbacks = project.feedbacks.all().order_by('-created_at')
    
    if request.method == 'POST' and request.user.is_employee:
        feedback_form = FeedbackForm(request.POST)
        if feedback_form.is_valid():
            feedback = feedback_form.save(commit=False)
            feedback.project = project
            feedback.author = request.user
            feedback.save()
            messages.success(request, 'Обратная связь добавлена!')
            return redirect('project_detail', pk=project.pk)
    else:
        feedback_form = FeedbackForm()
    
    return render(request, 'projects/project_detail.html', {
        'project': project,
        'feedbacks': feedbacks,
        'feedback_form': feedback_form
    })

@login_required
def lab_project_detail_view(request, pk):
    """Детали проекта для панели управления лаборатории"""
    if not request.user.is_employee:
        return HttpResponseForbidden("У вас нет прав для доступа к этой странице.")
    
    project = get_object_or_404(Project, pk=pk)
    feedbacks = project.feedbacks.all().order_by('-created_at')
    
    if request.method == 'POST':
        # Обработка изменения статуса
        if 'status' in request.POST:
            new_status = request.POST.get('status')
            if new_status in dict(Project.STATUS_CHOICES):
                project.status = new_status
                project.save()
                messages.success(request, 'Статус проекта обновлен!')
        
        # Обработка добавления обратной связи
        elif 'message' in request.POST:
            feedback_form = FeedbackForm(request.POST)
            if feedback_form.is_valid():
                feedback = feedback_form.save(commit=False)
                feedback.project = project
                feedback.author = request.user
                feedback.save()
                messages.success(request, 'Обратная связь добавлена!')
        
        return redirect('lab_project_detail', pk=project.pk)
    
    feedback_form = FeedbackForm()
    
    return render(request, 'lab/project_detail.html', {
        'project': project,
        'feedbacks': feedbacks,
        'feedback_form': feedback_form
    })

@login_required
def user_management_view(request):
    """Управление пользователями (только для модераторов)"""
    if request.user.role != 'moderator':
        return HttpResponseForbidden("У вас нет прав для доступа к этой странице.")
    
    users = User.objects.all().order_by('-date_joined')
    
    if request.method == 'POST':
        user_id = request.POST.get('user_id')
        new_role = request.POST.get('role')
        if user_id and new_role in dict(User.ROLE_CHOICES):
            user = get_object_or_404(User, id=user_id)
            user.role = new_role
            user.save()
            messages.success(request, f'Роль пользователя {user.username} обновлена!')
            return redirect('user_management')
    
    return render(request, 'lab/user_management.html', {'users': users})