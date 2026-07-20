from django.shortcuts import render
from listings.models import Listing
# Create your views here.
def index(request):
    listings = Listing.objects.order_by('-list_date')
    context = {'listings': listings}
    return render(request, 'pages/index.html', context)
def about(request):
    return render(request, 'pages/about.html')
def home(request):
    return render(request, 'pages/index.html')