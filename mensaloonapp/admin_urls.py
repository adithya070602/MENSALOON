from django.urls import path
from mensaloonapp import views
from mensaloonapp.admin_views import *
 
urlpatterns=[   
    path('',adminhomeview.as_view(),name='admin'),
    path('userverify/',userverify.as_view(),name='userverify'),
    path('approve/',approve.as_view(),name='approve'),
    path('reject/',reject.as_view(),name='reject'),
    path('addstaff/',addstaffview.as_view(),name='addstaff'),
    path('viewstaff',Viewstaff.as_view(),name='Viewstaff'),
    path('addservice/',addservice.as_view(),name='addservice'),
    path('viewservice/',viewservice.as_view(),name='viewservice'),
    path('editservice/',editservice.as_view(),name='editservice'),      
    path('deleteservice/',deleteservice.as_view(),name='deleteservice'),
    path('viewbooking/',viewbooking.as_view(),name='viewbooking'),
    path('assignstaff/', assignstaff.as_view(), name='assignstaff'),
    path('admin/reviewperformance/', reviewperformance.as_view(), name='reviewperformance'),
]