from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from accounts.forms import RegisterForm
from vehicles.models import Vehicle
from bookings.models import Booking


def register(request):
    if request.user.is_authenticated:
        return redirect("accounts:dashboard")
    form = RegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, "Your FixMyRide account has been created.")
        return redirect("accounts:dashboard")
    return render(request, "registration/register.html", {"form": form})


@login_required
def dashboard(request):
    vehicles = Vehicle.objects.filter(owner=request.user).order_by("-created_at")
    bookings = Booking.objects.filter(customer=request.user).select_related("vehicle", "service").order_by("-created_at")[:5]
    context = {
        "vehicle_count": vehicles.count(),
        "booking_count": Booking.objects.filter(customer=request.user).count(),
        "vehicles": vehicles[:5],
        "recent_bookings": bookings,
    }
    return render(request, "accounts/dashboard.html", context)
