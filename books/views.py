from django.shortcuts import render
from books.models import Book
from datetime import date
from django.core.paginator import Paginator, Page


def books_view(request):
    template = 'books/books_cataloge.html'
    context = {}
    return render(request, template, context)

def books_cataloge(request):
    template = 'books/books_list.html'
    books = Book.objects.all()
    context = {'books' : books}
    return render(request, template, context)

def books_data(request, year, month, day):
    template = 'books/books_list.html'
    pub_dates = date(int(year), int(month), int(day))
    books = Book.objects.all().order_by("pub_date")
    dates = [d.pub_date for d in books]
    try:
        page_index = dates.index(pub_dates)
    except ValueError:
        return render(request, template, {"error": "Книга с такой датой не найдена"})
    paginator = Paginator(books, 1)
    page = paginator.get_page(page_index + 1)

    current_book = books[page_index]

    prev_book = dates[page_index - 1] if page_index > 0 else None
    next_book = dates[page_index + 1] if page_index < len(books) - 1 else None



    context = {'books' : page,
               'page' : page,
               'prev_book' : prev_book,
               'next_book' : next_book}
    return render(request, template, context)