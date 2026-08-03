from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Contact
from .forms import ContactForm
from django.core.mail import send_mail

# Create your views here.
def contact(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        chef_email = request.POST.get('chef_email')
        message = request.POST.get('message')
        address = request.POST.get('address')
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
                        message = message, phone = phone, contact_date = contact_date, user_id = user_id, chef_email = chef_email, address = address)
        contact.save()
        '''send_mail(
            "Reservation Request",
            "There has been a reservation request for" + listing,
            "idag300250@gmail.com",
            [chef_email],
            fail_silently=False
        )
        '''
        
        messages.success(request, 'Your request has been submitted, restaurant will get back to you soon')
    return redirect('listings:listing', listing_id=listing_id)

def edit_contact(request, contact_id):
    contact = get_object_or_404(Contact, pk=contact_id)
    if request.method=="POST":
        form = ContactForm(request.POST, instance=contact)
        if form.is_valid():
            form.save()
            return redirect('accounts:dashboard')
    else:
        form = ContactForm(instance=contact)
    context = {'form': form, 'contact': contact}
    return render(request, 'contacts/edit_contact.html', context)

def delete_contact(request, contact_id):
    contact = get_object_or_404(Contact, pk=contact_id)
    contact.delete()
    return redirect('accounts:dashboard')