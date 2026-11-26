
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import FoodItem
from .forms import FoodItemForm
from donations.models import Donation
from datetime import date, timedelta
import csv
from django.http import HttpResponse


# 1. Display and Search Food Items
@login_required
def food_list(request):

    search = request.GET.get('search', '')

    foods = FoodItem.objects.all()

    if search:
        foods = foods.filter(
            name__icontains=search
        ) | foods.filter(
            category__icontains=search
        )

    return render(request, 'inventory/food_list.html', {
        'foods': foods,
        'search': search
    })


# 2. Add a New Food Item
@login_required
def add_food(request):

    if request.method == 'POST':
        form = FoodItemForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('food_list')

    else:
        form = FoodItemForm()

    return render(request, 'inventory/add_food.html', {
        'form': form
    })


# 3. Update Food Item
@login_required
def update_food(request, id):

    food = get_object_or_404(FoodItem, pk=id)

    if request.method == 'POST':
        form = FoodItemForm(request.POST, instance=food)

        if form.is_valid():
            form.save()
            return redirect('food_list')

    else:
        form = FoodItemForm(instance=food)

    return render(request, 'inventory/update_food.html', {
        'form': form
    })


# 4. Delete Food Item
@login_required
def delete_food(request, id):

    food = get_object_or_404(FoodItem, pk=id)

    if request.method == 'POST':
        food.delete()
        return redirect('food_list')

    return render(request, 'inventory/delete_food.html', {
        'food': food
    })


# 5. Expiry Date Alert
@login_required
def expiry_alert(request):

    foods = FoodItem.objects.all()

    today = date.today()
    upcoming_date = today + timedelta(days=3)

    expired_foods = foods.filter(
        expiry_date__lt=today
    )

    expiring_soon = foods.filter(
        expiry_date__gte=today,
        expiry_date__lte=upcoming_date
    )

    fresh_foods = foods.filter(
        expiry_date__gt=upcoming_date
    )

    return render(request, 'inventory/expiry_alert.html', {
        'expired_foods': expired_foods,
        'expiring_soon': expiring_soon,
        'fresh_foods': fresh_foods
    })



# 6. Dashboard
@login_required
def dashboard(request):
    today = date.today()
    upcoming_date = today + timedelta(days=3)

    # Total food items
    total_food = FoodItem.objects.count()

    # Expired food items
    expired_food = FoodItem.objects.filter(
        expiry_date__lt=today
    ).count()

    # Food expiring within 3 days
    expiring_soon = FoodItem.objects.filter(
        expiry_date__gte=today,
        expiry_date__lte=upcoming_date
    ).count()

    # Fresh food items
    fresh_food = FoodItem.objects.filter(
        expiry_date__gt=upcoming_date
    ).count()

    # Donation details
    total_donations = Donation.objects.count()

    available_donations = Donation.objects.filter(
        status='Available'
    ).count()

    return render(request, 'inventory/dashboard.html', {
        'total_food': total_food,
        'expired_food': expired_food,
        'expiring_soon': expiring_soon,
        'fresh_food': fresh_food,
        'total_donations': total_donations,
        'available_donations': available_donations,
    })


# 7. Low Stock Alert
@login_required
def low_stock_alert(request):

    low_stock_foods = FoodItem.objects.filter(
        quantity__lte=5
    )

    return render(request, 'inventory/low_stock_alert.html', {
        'low_stock_foods': low_stock_foods
    })
# 8. Download Food Inventory Report
@login_required
def export_food_csv(request):

    foods = FoodItem.objects.all()

    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="food_inventory_report.csv"'

    writer = csv.writer(response)

    writer.writerow([
        'Food Name',
        'Category',
        'Quantity',
        'Purchase Date',
        'Expiry Date',
        'Description'
    ])

    for food in foods:
        writer.writerow([
            food.name,
            food.category,
            food.quantity,
            food.purchase_date,
            food.expiry_date,
            food.description
        ])

    return response