

# Create your views here.
from django.shortcuts import render, get_object_or_404, redirect
from .models import Book
from .forms import BookForm
from django.db.models import Q, Sum
from django.contrib import messages

def book_list(request):
    books = Book.objects.all()
    query = request.GET.get('q', '').strip()
    publisher = request.GET.get('publisher', '').strip()

    if publisher:
        books = books.filter(publisher=publisher)
    if query:
        books = books.filter(Q(book_name__icontains=query) | Q(author_name__icontains=query))

    context = {
        'books': books,
        'publishers': Book.objects.values_list('publisher', flat=True).order_by('publisher').distinct(),
        'search_query': query,
        'selected_publisher': publisher,
        'total_books': Book.objects.count(),
        'total_value': Book.objects.aggregate(total=Sum('price'))['total'] or 0,
    }
    return render(request, 'book_list.html', context)


def book_detail(request, id):
    book = get_object_or_404(Book, id=id)
    return render(request, 'book_detail.html', {'book': book})

def book_create(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, f'Book "{form.instance.book_name}" was added.')
            return redirect('book_list')
    else:
        form = BookForm()
    return render(request, 'book_form.html', {'form': form})


def book_update(request, id):
    book = get_object_or_404(Book, id=id)
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            messages.success(request, f'Book "{form.instance.book_name}" was updated.')
            return redirect('book_detail', id=book.id)
    else:
        form = BookForm(instance=book)
    return render(request, 'book_form.html', {'form': form})


def book_delete(request, id):
    book = get_object_or_404(Book, id=id)
    if request.method == 'POST':
        book.delete()
        messages.success(request, f'Book "{book.book_name}"was deleted.')
        return redirect('book_list')
    return render(request, 'book_delete.html', {'book': book})