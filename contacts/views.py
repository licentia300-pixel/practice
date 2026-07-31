from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Contact
from django.core.mail import send_mail

# Create your views here.
def contact(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        chef_email = request.POST.get('chef_email')
        message = request.POST.get('message')
        listing = request.POST.get('listing')
        listing_id = request.POST.get('listing_id')
        phone = request.POST.get('phone')
        contact_date = request.POST.get('contact_date')
        user_id = request.POST.get('user_id')
        if request.user.is_authenticated:
            user_id = request.user.id
            has_contacted = Contact.objects.all().filter(listing_id=listing_id, user_id=user_id)
            if has_contacted:
                messages.error(request, "You have already booked this restaurant")
                return redirect('listings:listing', listing_id=listing_id)
        contact = Contact(listing = listing, listing_id = listing_id, name = name, email = email,
                        message = message, phone = phone, contact_date = contact_date, user_id = user_id, chef_email = chef_email)
        contact.save()
        '''send_mail(
            "Reservation Request",
            "There has been a reservation request for" + listing,
            "licentia300@gmail.com"
            [chef_email],
            fail_silently=False
        )
        '''
        messages.success(request, 'Your request has been submitted, restaurant will get back to you soon')
    return redirect('listings:listing', listing_id=listing_id)