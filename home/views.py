from django.shortcuts import render
from notes.models import Note  # Eğer notlar models.py'de 'Note' modelindeyse

def home(request):
    notes = Note.objects.filter(user=request.user) if request.user.is_authenticated else []
    return render(request, 'home.html', {'notes': notes})
