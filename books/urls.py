
from django.urls import path
from . import views

urlpatterns = [
    path("", views.book_list_page, name="book_list_page"),
    path("book/<int:book_id>/", views.book_detail_page, name="book_detail_page"),
]
