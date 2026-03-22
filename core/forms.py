from django import forms
from .models import ContactMessage, Resume, Experience, Education, Skill

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'


class ResumeForm(forms.ModelForm):
    class Meta:
        model = Resume
        fields = ['name', 'first_name', 'last_name', 'email', 'phone', 'profile_image']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'


class ExperienceForm(forms.ModelForm):
    start_date = forms.DateField(
        input_formats=['%d.%m.%Y'],
        widget=forms.TextInput(attrs={'placeholder': 'DD.MM.YYYY (e.g., 01.07.2024)'})
    )
    end_date = forms.DateField(
        input_formats=['%d.%m.%Y'],
        required=False,
        widget=forms.TextInput(attrs={'placeholder': 'DD.MM.YYYY (or leave blank if current)'})
    )

    class Meta:
        model = Experience
        fields = ['company_name', 'position', 'start_date', 'end_date', 'description']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'
        if 'description' in self.fields:
            self.fields['description'].widget.attrs.update({
                'rows': '4',
                'placeholder': 'Describe your main tasks and achievements...'
            })

class EducationForm(forms.ModelForm):
    start_date = forms.DateField(
        input_formats=['%d.%m.%Y'],
        widget=forms.TextInput(attrs={'placeholder': 'DD.MM.YYYY (e.g., 01.09.2016)'})
    )
    end_date = forms.DateField(
        input_formats=['%d.%m.%Y'],
        required=False,
        widget=forms.TextInput(attrs={'placeholder': 'DD.MM.YYYY (e.g., 30.06.2024)'})
    )

    class Meta:
        model = Education
        fields = ['institution', 'degree', 'start_date', 'end_date']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'



class SkillForm(forms.ModelForm):
    class Meta:
        model = Skill
        fields = ['name', 'level']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'