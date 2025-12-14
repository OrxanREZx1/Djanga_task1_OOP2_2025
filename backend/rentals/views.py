from django.shortcuts import get_object_or_404, render, redirect
from django.contrib import messages
from .models import Car
from .forms import BookingForm

def car_list(request):
    cars = Car.objects.all()
    return render(request, "rentals/car_list.html", {"cars": cars})

def car_detail(request, pk):
    car = get_object_or_404(Car, pk=pk)
    return render(request, "rentals/car_detail.html", {"car": car})

def booking_create(request, pk):
    car = get_object_or_404(Car, pk=pk)
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.car = car
            try:
                booking.full_clean()
                booking.save()
                return redirect("booking_success")
            except Exception as e:
                messages.error(request, str(e))
    else:
        form = BookingForm()
    return render(request, "rentals/booking_create.html", {"car": car, "form": form})

def booking_success(request):
    return render(request, "rentals/booking_success.html")
