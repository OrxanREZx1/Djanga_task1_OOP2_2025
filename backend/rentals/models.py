from django.db import models
from django.core.validators import MinValueValidator
from datetime import date

class Car(models.Model):
    make = models.CharField(max_length=50)
    model = models.CharField(max_length=50)
    year = models.PositiveIntegerField(validators=[MinValueValidator(1900)])
    daily_rate = models.DecimalField(max_digits=8, decimal_places=2)
    plate_number = models.CharField(max_length=20, unique=True)
    image = models.ImageField(upload_to="cars/", blank=True, null=True)  # uses MEDIA_ROOT/cars/

    class Meta:
        ordering = ["make", "model", "year"]

    def __str__(self):
        return f"{self.make} {self.model} ({self.year})"

    def is_available_for(self, start_date, end_date) -> bool:
        overlap = self.bookings.filter(
            start_date__lte=end_date,
            end_date__gte=start_date,
            status="CONFIRMED",
        ).exists()
        return not overlap


class Booking(models.Model):
    STATUS_CHOICES = [
        ("PENDING", "Pending"),
        ("CONFIRMED", "Confirmed"),
        ("CANCELLED", "Cancelled"),
    ]
    car = models.ForeignKey(Car, related_name="bookings", on_delete=models.CASCADE)
    customer_name = models.CharField(max_length=80)
    customer_email = models.EmailField()
    start_date = models.DateField()
    end_date = models.DateField()
    total_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="CONFIRMED")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.customer_name} → {self.car} ({self.start_date} to {self.end_date})"

    def clean(self):
        from django.core.exceptions import ValidationError
        if self.start_date > self.end_date:
            raise ValidationError("End date must be after start date.")
        if self.start_date < date.today():
            raise ValidationError("Start date cannot be in the past.")
        if not self.car.is_available_for(self.start_date, self.end_date):
            raise ValidationError("This car is not available for the selected dates.")

    def save(self, *args, **kwargs):
        days = (self.end_date - self.start_date).days + 1
        self.total_price = self.car.daily_rate * days
        super().save(*args, **kwargs)
