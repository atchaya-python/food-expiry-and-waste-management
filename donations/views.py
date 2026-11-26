
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Q

from .models import Donation
from .forms import DonationForm

import csv
from django.http import HttpResponse


# 1. Display, Search and Filter Donations
@login_required
def donation_list(request):
    donations = Donation.objects.all()

    status = request.GET.get('status', '')
    search = request.GET.get('search', '')
    donation_date = request.GET.get('donation_date', '')

    # Search by food name or donor name
    if search:
        donations = donations.filter(
            Q(food_name__icontains=search) |
            Q(donor_name__icontains=search)
        )

    # Filter by donation status
    if status in ['Available', 'Donated']:
        donations = donations.filter(status=status)

    # Filter by donation date
    if donation_date:
        donations = donations.filter(
            donation_date=donation_date
        )

    return render(request, 'donations/donation_list.html', {
        'donations': donations,
        'selected_status': status,
        'search': search,
        'selected_date': donation_date
    })


# 2. Add Donation
@login_required
def add_donation(request):
    if request.method == 'POST':
        form = DonationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('donation_list')
    else:
        form = DonationForm()

    return render(request, 'donations/add_donation.html', {
        'form': form
    })


# 3. Update Donation
@login_required
def update_donation(request, id):
    donation = get_object_or_404(Donation, id=id)

    if request.method == 'POST':
        form = DonationForm(request.POST, instance=donation)

        if form.is_valid():
            form.save()
            return redirect('donation_list')
    else:
        form = DonationForm(instance=donation)

    return render(request, 'donations/update_donation.html', {
        'form': form
    })


# 4. Delete Donation
@login_required
def delete_donation(request, id):
    donation = get_object_or_404(Donation, id=id)

    if request.method == 'POST':
        donation.delete()
        return redirect('donation_list')

    return render(request, 'donations/delete_donation.html', {
        'donation': donation
    })


# 5. Mark Donation as Donated
@login_required
def mark_donated(request, id):
    donation = get_object_or_404(Donation, id=id)

    if request.method == 'POST':
        donation.status = 'Donated'
        donation.save()

    return redirect('donation_list')
# 6. Download Donation Report
@login_required
def export_donations_csv(request):
    donations = Donation.objects.all()

    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="donation_report.csv"'

    writer = csv.writer(response)

    writer.writerow([
        'Food Name',
        'Quantity',
        'Donor Name',
        'Contact',
        'Pickup Address',
        'Donation Date',
        'Status'
    ])

    for donation in donations:
        writer.writerow([
            donation.food_name,
            donation.quantity,
            donation.donor_name,
            donation.contact,
            donation.pickup_address,
            donation.donation_date,
            donation.status
        ])

    return response