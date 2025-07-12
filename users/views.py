from django.shortcuts import render
from .models import Profile

def profileView(request):
    
    page = 'profile'
    page_title = 'User Profile'
    
    # Display all the content
    user_profiles = Profile.objects.all()   
    
    # To get a specific content (ex: username = test)
    specific_user = Profile.objects.get(username='test')
    
    context = {
        'page': page,
        'page_title': page_title,
        'user_profiles': user_profiles,
        'specific_user': specific_user,
    }
    
    return render(request, 'users/profile.html', context)