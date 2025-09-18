from django import forms
from .models import Book, Comment

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ["author", "title",  "description",  "image", "has_stock", "discount",  "price"]

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ["book", "comment" ]
