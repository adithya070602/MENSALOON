from django.urls import path
from flask import views
from mensaloonapp.user_views import *
 
urlpatterns=[
    path('',userhomeview.as_view(),name='user'),
    path('user/viewservice/',userviewservice.as_view(), name='userviewservice'),
    path('user/service-details/',servicedetails.as_view(), name='service_details'),
    path('user/bookingdetails/',mybookings.as_view(), name='bookingdetails'),
    path('user/cancelbooking/', cancelbooking.as_view(), name='cancelbooking'),
    path('user/payment/', paymentpage.as_view(), name='paymentpage'),
    path('user/confirmpayment/', confirmpayment.as_view(), name='confirmpayment'),
    path('user/rating/', ratingpage.as_view(), name='ratingpage'),
]

