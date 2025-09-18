from django.shortcuts import render, redirect, get_object_or_404
from.models import Comment, Book, Like 
from.forms import CommentForm, BookForm
from.serializers import CommentSerializer, BookSerializer 
from.tasks import send_created_book_email
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer

class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer

@action(detail=True, methods=['post'])
def toggle_like(self, request, pk=None):
    book = self.get_object()
    like = Like.objects.filter(book=book, comment__isnull=True).first()

    if like:
        like.delete()
        message = "Unliked"
    else:
        Like.objects.create(book=book, comment=None)
        message = "Liked Successfully"

    return Response({"message": message, "like_count": book.likes.filter(comment__isnull=True).count()})
#Comment CRUD:

def comment_list(request):
    comments = Comment.objects.all()
    return render(request,  "comment_list.html",  {"comments": comments})

def create_comment(request):
    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("comment_list")
    else:
        form = CommentForm()
    return render(request,  "create_comment.html",  {"form": form})

def update_comment(request, pk):
    comment = get_object_or_404(Comment, pk=pk)
    if request.method == "POST":
        form = CommentForm(request.POST,  instance=comment)
        if form.is_valid():
            form.save()
            return redirect("comment_list")
    else:
        form = CommentForm(instance=comment)
    return render(request,  "update_comment.html",  {"form": form})

def delete_comment(request, pk):
    comment = get_object_or_404(Comment, pk=pk)
    if request.method == "POST":
        comment.delete()
        return redirect("comment_list")
    return render(request,  "delete_comment.html",  {"comment": comment})


#Book CRUD:

def book_list(request):
    books = Book.objects.all()
    return render(request,  "book_list.html",  {"books": books})

def create_book(request):
    if request.method == "POST":
        form = BookForm(request.POST, request.FILES)
        if form.is_valid():
            book = form.save()
            send_created_book_email.delay(book.title)
            return redirect("book_list")
    else:
        form = BookForm()
    return render(request,  "create_book.html",  {"form": form})

def update_book(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == "POST":
        form = BookForm(request.POST, request.FILES, instance=book)
        if form.is_valid():
            form.save()
            return redirect("book_list")
    else:
        form = BookForm(instance=book)
    return render(request,  "update_book.html",  {"form": form})

def delete_book(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == "POST":
        book.delete()
        return redirect("book_list")
    return render(request,  "delete_book.html",  {"book": book})