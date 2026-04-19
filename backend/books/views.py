from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import get_object_or_404

from .models import Book
from .serializers import BookSerializer
from .rag import generate_answer


# GET all books
@api_view(['GET'])
def get_books(request):
    books = Book.objects.all()
    serializer = BookSerializer(books, many=True)
    return Response(serializer.data)


# GET single book
@api_view(['GET'])
def get_book_detail(request, id):
    book = get_object_or_404(Book, id=id)
    serializer = BookSerializer(book)
    return Response(serializer.data)


# POST add book
@api_view(['POST'])
def add_book(request):
    serializer = BookSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors)


# AI Q&A API
@api_view(['POST'])
def ask_question(request):
    question = request.data.get("question")

    answer = generate_answer(question)

    return Response({
        "question": question,
        "answer": answer
    })