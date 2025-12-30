from django.urls import path
from .views import AutorView, BookView, ToolsWiew

urlpatterns = [
    path('authors/', AutorView.as_view()),
    path('books/', BookView.as_view()),
    path('Tools/', ToolsView.as_view()),
]
