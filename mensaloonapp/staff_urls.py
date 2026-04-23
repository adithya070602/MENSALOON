from django.urls import path
from mensaloonapp.staff_views import *
 
urlpatterns=[
    path('',staffhomeview.as_view(),name='staff'),
    path('staff/viewappointments/', staffappointments.as_view(), name='staffappointments'),
    path('staff/completestatus/', completestatus.as_view(), name='completestatus'),
    path('staff/availability/', staffavailability.as_view(), name='staffavailability'),
    path('staff/reviews/', staffreviews.as_view(), name='staffreviews'),
    path('staff/earnings/', staffearnings.as_view(), name='staffearnings'),
]