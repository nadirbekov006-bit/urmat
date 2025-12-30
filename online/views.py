from django.shortcuts import render
from rest_framework import generics
from .serializers import *


class AutorView(generics.ListCreateAPIView):
    queryset = Autor.objects.all()
    serializer_class = AutorSerializer


class BookView(generics.ListCreateAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer


class ToolsViewSet(viewsets.ListCreateAPIView):
    queryset = Tools.objects.all()
    serializer_class = ToolsSerializer
