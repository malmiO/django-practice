from .models import TodoItem
from rest_framework import serializers

class TodoItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = TodoItem
        fields = '__all__' # this represents all fields in the model
        # Alternatively, you can specify specific fields like this:
        # fields = ['id', 'title', 'description', 'completed']