from django.urls import path, include
from rest_framework.routers import DefaultRouter
from.views import CommentViewSet,  BookViewSet

router = DefaultRouter()

router.register(r'comments',  CommentViewSet)
router.register(r'books',  BookViewSet)

urlpatterns = [
    path("api/",  include(router.urls)),
]