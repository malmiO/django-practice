from django.shortcuts import render
from .models import TodoItem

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