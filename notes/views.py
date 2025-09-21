from django.shortcuts import render, redirect, get_object_or_404, Http404
from .models import Note
from .forms import NoteForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q

@login_required(login_url='login_page')
def todo_list(request):
    query = request.GET.get('q')
    notes = Note.objects.filter(user=request.user)

    if query:
        notes = notes.filter(
            Q(title__icontains=query) |
            Q(created_date__icontains=query)
        )

    return render(request, 'notes/note_list.html', {'notes': notes})

# Not oluşturma – sadece giriş yapan oluşturabilir
@login_required(login_url='login_page')
def create_todo_list(request):
    if request.method == 'POST':
        form = NoteForm(request.POST)
        if form.is_valid():
            note = form.save(commit=False)
            note.user = request.user
            note.save()
            return redirect('note_index')
    else:
        form = NoteForm()
    return render(request, 'notes/note_form.html', {'form': form})

# Not güncelleme – sadece kendi notunu ve giriş yaptıysa
@login_required(login_url='login_page')
def note_update(request, id):
    note = get_object_or_404(Note, id=id)
    if note.user != request.user:
        raise Http404()  # başka birinin notunu düzenleyemezsin

    if request.method == 'POST':
        form = NoteForm(request.POST, request.FILES, instance=note)
        if form.is_valid():
            form.save()
            return redirect('note_index')
    else:
        form = NoteForm(instance=note)

    return render(request, 'notes/note_update.html', {'form': form})

# Not silme – sadece kendi notunu ve giriş yaptıysa
@login_required(login_url='login_page')
def note_delete(request, note_id):
    note = get_object_or_404(Note, id=note_id)
    if note.user != request.user:
        raise Http404()  # başka birinin notunu silemezsin

    note.delete()
    return redirect('note_index')

# Not detay – giriş yapmamış kimse görmemeli
@login_required(login_url='login_page')
def note_detail(request, id):
    note = get_object_or_404(Note, id=id)
    if note.user != request.user:
        raise Http404()  # başkasının notunu görüntüleyemezsin

    return render(request, 'notes/note_detail.html', {'note': note})
