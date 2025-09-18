from celery import shared_task
from django.core.mail import send_mail

@shared_task
def send_created_book_email(book_title):
    send_mail(
        subject="New Created the Book",
        message=f"New Added the Book: {book_title}",
        from_email="eldar6251@gmail.com",
        recipient_list=["liyev8024@gmail.com"],
        fail_silently=False
    )