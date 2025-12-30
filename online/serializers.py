from rest_framework import serializers
from .models import *


class AutorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Autor
        fields = "__all__"


class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = "__all__"


class ToolsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tools
        fields = "__all__"
