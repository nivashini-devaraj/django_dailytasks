from django.shortcuts import render, redirect, get_object_or_404
from .models import Book
from .forms import BookForm

# App Home
def app_home(request):
    return render(request, 'd7mp1/app_home.html')

# List all books
def book_list(request):
    books = Book.objects.all()
    return render(request, 'd7mp1/book_list.html', {'books': books})

# Add book
def book_add(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('book_list')
    else:
        form = BookForm()
    return render(request, 'd7mp1/book_form.html', {'form': form, 'action': 'Add'})

# Edit book
def book_edit(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect('book_list')
    else:
        form = BookForm(instance=book)
    return render(request, 'd7mp1/book_form.html', {'form': form, 'action': 'Edit'})

# Delete book
def book_delete(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        book.delete()
        return redirect('book_list')
    return render(request, 'd7mp1/book_confirm_delete.html', {'book': book})


from rest_framework import generics, permissions, throttling
from .models import Book
from .serializers import BookSerializer

# API Views with throttling
class BookListCreateVersionedAPIView(generics.ListCreateAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    permission_classes = [permissions.IsAuthenticated]
    throttle_classes = [throttling.UserRateThrottle]

    def get_serializer_context(self):
        context = super().get_serializer_context()
        context['version'] = self.request.version
        return context

class BookRetrieveUpdateDestroyVersionedAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    throttle_classes = [throttling.UserRateThrottle]

    def get_permissions(self):
        if self.request.method == 'DELETE':
            return [permissions.IsAdminUser()]
        return [permissions.IsAuthenticated()]