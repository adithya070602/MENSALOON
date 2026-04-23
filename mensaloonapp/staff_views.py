from django.shortcuts import render
from django.views.generic import TemplateView,View
from django.contrib.auth.models import User
from mensaloonapp.models import *
from django.contrib.auth import login, authenticate
from django.shortcuts import render,redirect
from django.http import HttpResponse
 
class staffhomeview(TemplateView):
    template_name="staff/index.html"

class staffappointments(TemplateView):

    template_name = "staff/view_appointments.html"

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        staff = AddStaff.objects.get(user=self.request.user)

        bookings = Booking.objects.filter(
            staff=staff
        ).exclude(status="Cancelled")

        context['bookings'] = bookings

        return context

class completestatus(View):

    def get(self, request):

        id = request.GET.get('id')

        booking = Booking.objects.get(id=id)

        booking.status = "Completed"

        booking.save()

        return HttpResponse(
            "<script>alert('Service Completed');window.location='/staff'</script>"
        )
                
class staffavailability(TemplateView):

    template_name = "staff/availability.html"

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        staff = AddStaff.objects.get(user=self.request.user)

        context['staff'] = staff

        return context


    def post(self, request):

        staff = AddStaff.objects.get(user=request.user)

        status = request.POST.get('availability')

        staff.availability = status
        staff.save()

        return HttpResponse(
        "<script>alert('Availability Updated');window.location='/staff'</script>")
        
class staffreviews(TemplateView):

    template_name = "staff/view_reviews.html"

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        staff = AddStaff.objects.get(user=self.request.user)

        reviews = Booking.objects.filter(
            staff=staff,
            rating__isnull=False
        )

        context['reviews'] = reviews

        return context
    
from django.db.models import Sum
from django.views.generic import TemplateView
from datetime import date

class staffearnings(TemplateView):

    template_name = "staff/earnings.html"

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        staff = AddStaff.objects.get(user=self.request.user)

        total_earnings = Booking.objects.filter(
            staff=staff,
            status="Completed",
            payment_status="Paid"
        ).aggregate(total=Sum('total_price'))['total'] or 0

        today_earnings = Booking.objects.filter(
            staff=staff,
            status="Completed",
            payment_status="Paid",
            date=date.today()
        ).aggregate(total=Sum('total_price'))['total'] or 0

        services_done = Booking.objects.filter(
            staff=staff,
            status="Completed"
        ).count()

        context['total_earnings'] = total_earnings
        context['today_earnings'] = today_earnings
        context['services_done'] = services_done

        return context