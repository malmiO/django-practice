from django.shortcuts import render
from .models import Review
from .forms import ReviewForm

def reviewListView(request):
    page = 'reviews'
    page_title = 'Reviews List'
    
    reviews = Review.objects.all()
    
    # filter ratings
    rating_2_reviews = Review.objects.filter(rating=2)

    #submit a review
    form = ReviewForm()
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            form.save()

    context = {
        'page': page,
        'page_title': page_title,
        'reviews': reviews,
        'rating_2_reviews': rating_2_reviews,
        'form': form,
    }
    
    return render(request, 'reviews/reviews.html', context)