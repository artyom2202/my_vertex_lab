from django import forms
from .models import Project, Feedback

class ProjectForm(forms.ModelForm):
    """Форма проекта"""
    tags = forms.ModelMultipleChoiceField(
        queryset=None,
        widget=forms.CheckboxSelectMultiple,
        required=False,
        label='Теги'
    )
    
    class Meta:
        model = Project
        fields = ['title', 'description', 'file', 'tags']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Введите название проекта'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Опишите ваш проект'
            }),
            'file': forms.FileInput(attrs={
                'class': 'form-control'
            })
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['tags'].queryset = self.fields['tags'].queryset or Tag.objects.all()

class FeedbackForm(forms.ModelForm):
    """Форма обратной связи"""
    class Meta:
        model = Feedback
        fields = ['message', 'is_public']
        widgets = {
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Введите ваше сообщение'
            }),
            'is_public': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            })
        }