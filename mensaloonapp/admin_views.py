from django.shortcuts import render
from django.views.generic import TemplateView,View
from django.contrib.auth.models import User
from mensaloonapp.models import *
from django.contrib.auth import login, authenticate
from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.db.models import Sum
from datetime import date
 
class adminhomeview(TemplateView):
    template_name="admin/index.html"

class userverify(TemplateView):
    template_name="admin/verify_user.html"
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        user = UserSignup.objects.all()

        context['user'] = user
        return context

class approve(View):
    def dispatch(self, request, *args, **kwargs):
 
        id = request.GET['id']
        user = User.objects.get(pk=id)
        user.last_name='1'
        user.save()
        return HttpResponse(f"<script>alert(' Account Approved ');window.location.href='/admin/'</script>")          
    
class reject(View):
    def dispatch(self, request, *args, **kwargs):
        id = request.GET['id']
        user = User.objects.get(pk=id)
        user.last_name='2'
        user.save()
        return HttpResponse(f"<script>alert(' Account Rejected ');window.location.href='/admin/'</script>")          

class addstaffview(TemplateView):
    template_name = "admin/add_staff.html"
    def post(self,request,*args,**kwargs):
        name=request.POST['name']
        email=request.POST['email']
        password=request.POST['password']
        phone=request.POST['phone']
        address=request.POST['address']
        proof=request.FILES['proof']
        image=request.FILES['image']
        username=request.POST['username']
        password=request.POST['password']
        specialization=request.POST['specialization']   

        if User.objects.filter(username=username).exists():
            return HttpResponse(f"<script>alert('Username already exists');window.location.href='/addstaff/'</script>")          
        else:
            user = User.objects.create_user(username=username,password=password,email=email,first_name=name,last_name='1')
            user.save()
            se=AddStaff()
            se.user=user
            se.phone=phone
            se.address=address
            se.image=image
            se.proof=proof
            se.specialization=specialization
            se.save()
            userType=usertype()
            userType.user=user
            userType.type="staff"
            userType.save()
            
            return HttpResponse(f"<script>alert('Staff Added Successfully');window.location.href='/admin/'</script>")       

class Viewstaff(TemplateView):
    template_name="admin/view_staff.html"
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        staff = AddStaff.objects.filter(user__last_name='1',user__is_staff='0',user__is_active='1')

        context['staff'] = staff
        return context   

class addservice(TemplateView):

    template_name = "admin/add_service.html"

    def post(self,request,*args,**kwargs):

        category = request.POST['category']
        service_name = request.POST['service_name']
        price = request.POST['price']
        description = request.POST['description']
        duration = request.POST['duration']

        image = request.FILES['image']

        se = AddService()

        se.category = category
        se.service_name = service_name
        se.price = price
        se.description = description
        se.duration = duration
        se.image = image
        se.user = request.user

        se.save()

        return HttpResponse(
        "<script>alert('Service Added Successfully');window.location='/admin/'</script>")
            
class viewservice(TemplateView):
    template_name="admin/view_service.html"
    
    def get_context_data(self, **kwargs):
        context = super(viewservice,self).get_context_data(**kwargs)

        service = AddService.objects.all()

        context['service'] = service
        return context          
    
class deleteservice(View):
    def dispatch(self, request, *args, **kwargs):
        id = request.GET['id']
        service = AddService.objects.get(pk=id)
        service.delete()
        return HttpResponse(f"<script>alert(' Service Deleted ');window.location.href='/admin/viewservice/'</script>")
 
class editservice(TemplateView):

    template_name = "admin/edit_service.html"

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        id = self.request.GET.get('id')

        service = AddService.objects.filter(pk=id).first()

        if service:
            context['service'] = service

        return context


    def post(self, request, *args, **kwargs):

        id = request.GET.get('id')

        service = AddService.objects.filter(pk=id).first()

        if not service:

            return HttpResponse(
            "<script>alert('Service not found');history.back()</script>"
            )

        service.category = request.POST.get('category')

        service.service_name = request.POST.get('service_name')

        service.price = request.POST.get('price')

        service.description = request.POST.get('description')

        service.duration = request.POST.get('duration')

        service.slot_limit = request.POST.get('slot_limit')

        if request.FILES.get('image'):

            service.image = request.FILES.get('image')

        service.save()

        return HttpResponse(
        "<script>alert('Service Updated Successfully');window.location.href='/admin/viewservice/'</script>"
        )
        
            
from django.views.generic import TemplateView
from django.db.models import Sum
from django.utils import timezone

from django.views.generic import TemplateView
from django.db.models import Sum
from django.utils import timezone
from mensaloonapp.models import Booking, AddStaff


class viewbooking(TemplateView):

    template_name = "admin/view_bookings.html"

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        bookings = Booking.objects.select_related(
            'user__user', 'service', 'staff__user'
        ).all().order_by('-date', '-time', '-id')

        staff = AddStaff.objects.select_related('user').all()

        now = timezone.now()

        today_income = Booking.objects.filter(
            date=now.date(),
            payment_status="Paid"
        ).aggregate(total=Sum('total_price'))['total'] or 0

        total_income = Booking.objects.filter(
            payment_status="Paid"
        ).aggregate(total=Sum('total_price'))['total'] or 0

        pending_income = Booking.objects.filter(
            payment_status="Pending"
        ).exclude(status="Cancelled").aggregate(total=Sum('total_price'))['total'] or 0

        context['bookings'] = bookings
        context['staff'] = staff
        context['today_income'] = today_income
        context['total_income'] = total_income
        context['pending_income'] = pending_income

        return context
    
from django.views import View
from django.http import HttpResponse
from mensaloonapp.models import *

class assignstaff(View):
    def post(self, request):

        booking_id = request.POST.get('booking_id')
        staff_id = request.POST.get('staff')

        booking = Booking.objects.get(id=booking_id)
        staff = AddStaff.objects.get(id=staff_id)

        # check staff availability status
        if staff.availability != "Available":

            return HttpResponse(
            "<script>alert('Staff not available');history.back()</script>"
            )

        # check if staff already has booking at same time
        conflict = Booking.objects.filter(
            staff=staff,
            date=booking.date,
            time=booking.time
        ).exclude(status="Cancelled")

        if conflict.exists():

            return HttpResponse(
            "<script>alert('Staff already booked at this time');history.back()</script>"
            )

        booking.staff = staff
        booking.status = "Assigned"
        booking.save()

        return HttpResponse(
        "<script>alert('Staff Assigned Successfully');window.location='/admin/viewbooking/'</script>"
        )

        
from django.db.models import Avg, Count, Sum
from django.views.generic import TemplateView

class reviewperformance(TemplateView):

    template_name = "admin/review_performance.html"

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        reviews = Booking.objects.filter(rating__isnull=False)

        staff_stats = AddStaff.objects.annotate(
            total_services=Count('booking'),
            avg_rating=Avg('booking__rating'),
            total_reviews=Count('booking__rating')
        )

        context['reviews'] = reviews
        context['staff_stats'] = staff_stats

        return context