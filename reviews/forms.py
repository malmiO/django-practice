from django import forms
from .models import Review


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['owner', 'comment', 'rating']
        labels = {
            'owner': 'Reviewer',
            'comment': 'Review Comment',
            'rating': 'Rating (1-5)',
        }
        
    def __init__(self, *args, **kwargs):
        super(ReviewForm, self).__init__(*args, **kwargs)
        
        self.fields['owner'].widget.attrs.update({'class': 'form-control'})
        self.fields['rating'].widget = forms.NumberInput(attrs={'min': 1, 'max': 5})
        self.fields['comment'].widget.attrs.update({'type': 'textarea', 'rows': 2, 'cols': 40})