from django.shortcuts import render, redirect
from django.views.generic import TemplateView, View
from django.contrib.auth.models import User
from django.http import HttpResponse
from django.utils import timezone

from mensaloonapp.models import *

from datetime import date, datetime, timedelta


class userhomeview(TemplateView):
    template_name = "user/index.html"


class userviewservice(TemplateView):

    template_name = "user/view_service.html"

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        services = AddService.objects.all()

        context['services'] = services

        return context


from datetime import date, datetime, timedelta
from django.views.generic import TemplateView
from django.http import HttpResponse
from mensaloonapp.models import *
from django.contrib.auth.models import User


class servicedetails(TemplateView):

    template_name = "user/service_details.html"

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        service_id = self.request.GET.get('id')
        service = AddService.objects.get(id=service_id)

        staff_list = AddStaff.objects.filter(availability="Available")

        staff_bookings = Booking.objects.filter(
            service=service
        ).exclude(status="Cancelled")

        context['service'] = service
        context['staff_list'] = staff_list
        context['staff_bookings'] = staff_bookings
        context['today'] = date.today()

        return context


    def post(self, request):

        service_id = request.GET.get('id')
        service = AddService.objects.get(id=service_id)

        user = UserSignup.objects.get(user=request.user)

        date_value = request.POST.get("date")
        time_value = request.POST.get("time")

        # Remove seconds if browser sends HH:MM:SS
        time_value = time_value[:5]

        # Selected booking datetime
        selected_datetime = datetime.strptime(
            f"{date_value} {time_value}",
            "%Y-%m-%d %H:%M"
        )

        # Get bookings for same date
        bookings = Booking.objects.filter(
            date=date_value
        ).exclude(status="Cancelled")

        # Check 40 minute gap rule
        for booking in bookings:

            existing_time = str(booking.time)[:5]

            existing_datetime = datetime.strptime(
                f"{booking.date} {existing_time}",
                "%Y-%m-%d %H:%M"
            )

            difference = abs((selected_datetime - existing_datetime).total_seconds()) / 60

            if difference < 40:

                return HttpResponse(
                "<script>alert('Another booking exists within 40 minutes. Please choose another time.');history.back()</script>"
                )

        # CREATE BOOKING
        Booking.objects.create(
            user=user,
            service=service,
            date=date_value,
            time=time_value,
            quantity=1,
            total_price=service.price,
            status="Pending",
            payment_status="Pending"
        )

        return HttpResponse(
        "<script>alert('Booking Successful');window.location='/user'</script>"
        )

class mybookings(TemplateView):

    template_name = "user/view_booking.html"

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        user = UserSignup.objects.get(user=self.request.user)

        bookings = Booking.objects.filter(user=user).order_by('-id')

        context['bookings'] = bookings

        return context


class cancelbooking(View):

    def get(self, request):

        id = request.GET.get('id')

        booking = Booking.objects.get(id=id)

        booking.status = "Cancelled"

        booking.save()

        return HttpResponse(
        "<script>alert('Booking Cancelled');window.location='/user'</script>"
        )


class paymentpage(TemplateView):

    template_name = "user/payment.html"

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        id = self.request.GET.get('id')

        booking = Booking.objects.get(id=id)

        context['booking'] = booking

        return context


class confirmpayment(View):

    def post(self, request):

        booking_id = request.POST.get('booking_id')

        booking = Booking.objects.get(id=booking_id)

        booking.payment_status = "Paid"

        booking.save()

        return HttpResponse(
        "<script>alert('Payment Successful');window.location='/user'</script>"
        )


class ratingpage(TemplateView):

    template_name = "user/rating.html"

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        id = self.request.GET.get('id')

        booking = Booking.objects.get(id=id)

        context['booking'] = booking

        return context


    def post(self, request):

        booking_id = request.POST.get('booking_id')

        rating = request.POST.get('rating')

        feedback = request.POST.get('feedback')

        booking = Booking.objects.get(id=booking_id)

        booking.rating = rating
        booking.feedback = feedback

        booking.save()

        return HttpResponse(
        "<script>alert('Thank you for your feedback');window.location='/user'</script>"
        )