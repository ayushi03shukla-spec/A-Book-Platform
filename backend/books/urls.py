from django.urls import path
from .views import get_books, get_book_detail, add_book, ask_question

urlpatterns = [
    path('books/', get_books),
    path('books/<int:id>/', get_book_detail),
    path('books/add/', add_book),
    path('ask/', ask_question),
]