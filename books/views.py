
from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator

from .models import Book


def book_list_page(request):
    books = Book.objects.filter(
        is_available=True
    ).order_by("title")

    paginator = Paginator(books, 5)
    page = paginator.get_page(request.GET.get("page"))

    return render(request, "books/list.html", {
        "page": page
    })


def book_detail_page(request, book_id):
    book = get_object_or_404(Book, id=book_id)

    return render(request, "books/detail.html", {
        "book": book
    })
