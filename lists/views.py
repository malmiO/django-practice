from django.shortcuts import render
import rest_framework
from .models import TodoItem
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import TodoItemSerializer

def indexView(request):
    page = 'index'
    page_title = 'Lists Index'
    
    items = TodoItem.objects.all()
    
    context = {
        'page': page,
        'page_title': page_title,
        'items': items,
    }
    return render(request, 'lists/index.html', context)


@api_view(['GET', 'POST'])
def todoListApiView(request):
    if request.method == 'GET':
        items = TodoItem.objects.all()
        
        search = request.GET.get('search', '')
        
        if search:
            items = items.filter(task__icontains=search) # case-insensitive search for task
        
        serializer = TodoItemSerializer(items, many=True)
        return Response(serializer.data)
    
    if request.method == 'POST':
        serializer = TodoItemSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)

    return Response(serializer.errors, status=400)

@api_view(['GET', 'PUT', 'DELETE'])
def todoListApiUidView(request, pk):
    item = TodoItem.objects.get(uid=pk)
    
    if request.method == 'GET':
        serializer = TodoItemSerializer(item, many=False)
        return Response(serializer.data)
    
    if request.method == 'PUT':
        serializer = TodoItemSerializer(item, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)
    
    if request.method == 'DELETE':
        item.delete()
        return Response(status=204)

