from django.db import models


class Book(models.Model):
    author = models.CharField(max_length=50)
    title = models.CharField(max_length=100)
    description = models.TextField()
    page_count = models.PositiveIntegerField(default=0)
    stock_count = models.PositiveIntegerField(default=0)
    image = models.ImageField(upload_to="book_image", null=True, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    has_stock = models.BooleanField(default=False)
    discount = models.IntegerField(default=0)

    def __str__(self):
        return self.title

    def get_discount_price(self):
      if self.discount > 0:
        return self.price - (self.price * self.discount / 100)
      return self.price


class Comment(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name="comments")
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.book.title} - {self.comment[:20]}"


class Like(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name="likes")
    comment = models.ForeignKey(Comment, on_delete=models.CASCADE, related_name="comment_likes", null=True, blank=True)

    def __str__(self):
        return f"Like for {self.book.title}"
