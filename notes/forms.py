from django import forms
from .models import Note

class NoteForm(forms.ModelForm):
   
   class Meta:
        model = Note
        fields = ["title", "content", "image", "completion_date"]
        widgets = {
            'completion_date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }