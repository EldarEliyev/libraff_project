from django.urls import path
from.views import comment_list, create_comment, update_comment, delete_comment, book_list, create_book, update_book, delete_book

urlpatterns = [
    # Comments
    path("comments/", comment_list, name="comment_list"),
    path("comments/create/", create_comment, name="create_comment"),
    path("comments/update/<int:pk>/", update_comment, name="update_comment"),
    path("comments/delete/<int:pk>/", delete_comment, name="delete_comment"),

    # Books
    path("books/", book_list, name="book_list"),
    path("books/create/", create_book, name="create_book"),
    path("books/update/<int:pk>/", update_book, name="update_book"),
    path("books/delete/<int:pk>/", delete_book, name="delete_book"),
]
