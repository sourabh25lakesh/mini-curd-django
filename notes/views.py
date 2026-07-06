from django.shortcuts import render, redirect, get_object_or_404
from .models import Note
from .forms import NoteForm


def home(request):
    query = request.GET.get('q')

    notes = Note.objects.filter(is_deleted=False).order_by('-created_at')

    if query:
        notes = notes.filter(name__icontains=query)

    if request.method == 'POST':
        form = NoteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = NoteForm()

    return render(request, 'notes/home.html', {
        'form': form,
        'notes': notes,
        'query': query
    })


def update_note(request, note_id):
    note = get_object_or_404(Note, id=note_id, is_deleted=False)

    if request.method == 'POST':
        form = NoteForm(request.POST, instance=note)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = NoteForm(instance=note)

    return render(request, 'notes/update.html', {
        'form': form,
        'note': note
    })


def delete_note(request, note_id):
    note = get_object_or_404(Note, id=note_id)

    if request.method == 'POST':
        note.is_deleted = True
        note.save()
        return redirect('home')

    return render(request, 'notes/confirm_delete.html', {
        'note': note
    })


def history(request):
    notes = Note.objects.filter(is_deleted=True).order_by("-created_at")

    return render(request, "notes/history.html", {
        "notes": notes
    })


def restore_note(request, note_id):
    note = get_object_or_404(Note, id=note_id, is_deleted=True)

    note.is_deleted = False
    note.save()

    return redirect('history')


def permanent_delete(request, note_id):
    note = get_object_or_404(Note, id=note_id, is_deleted=True)

    note.delete()

    return redirect('history')