from django.shortcuts import render
from .forms import ScholarshipForm

# Create your views here.
def index(reqest):
    form = ScholarshipForm()
    if reqest.method == 'POST':
        form = ScholarshipForm(reqest.POST)
        if form.is_valid():
            form.save()
    context = {
        'form': form 
    }
    return render(reqest, 'index.html', context)