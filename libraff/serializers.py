from rest_framework import serializers
from .models import Comment, Book

class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment 
        fields = "__all__"

class BookSerializer(serializers.ModelSerializer):
    like_count = serializers.SerializerMethodField()
    comments = CommentSerializer(many=True, read_only=True)

    class Meta:
        model = Book 
        fields =  ["id", "author", "title", "description", "like_count", "comments",  "price"] 
    def get_like_count(self, obj):
        return obj.likes.filter(comment__isnull=True).count()
