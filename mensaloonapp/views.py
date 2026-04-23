from django.shortcuts import render
from django.views.generic import TemplateView
from django.contrib.auth.models import User
from mensaloonapp.models import *
from django.contrib.auth import authenticate, login
from django.shortcuts import render,redirect
from django.http import HttpResponse

class indexview(TemplateView):
    template_name="index.html"
    
class loginView(TemplateView): 
    template_name="login.html"
    
    def post(self,request,*args,**kwargs):
        username=request.POST['username']
        password=request.POST['password']
        
        user=authenticate(username=username,password=password)
        if user is not None: 
            
            login(request,user)
            if user.last_name=='1':
                if user.is_superuser:
                    return redirect('/admin')
                elif usertype.objects.get(user_id=user.id).type == "staff":
                    return redirect('/staff')
                elif usertype.objects.get(user_id=user.id).type == "user":
                    return redirect('/user')
            else:
                return render(request,'login.html',{'message':" User Account Not Authenticated"})
        else:

            return render(request,'login.html',{'message':"Invalid Username or Password"})


class userSignup(TemplateView):
    template_name="user_signup.html"
    
    def post(self,request,*args,**kwargs):
        name=request.POST['name']
        phone=request.POST['phone']
        email=request.POST['email']
        address=request.POST['address']
        username=request.POST['username']
        password=request.POST['password']
        image=request.FILES['image']
        
        if User.objects.filter(username=username).exists():
            return HttpResponse(f"<script>alert('Username already exists');window.location.href='/userSignup/'</script>")          
        else:
            user = User.objects.create_user(username=username,password=password,email=email,first_name=name,last_name='0')
            user.save()
            se=UserSignup()
            se.user=user
            se.phone=phone
            se.address=address
            se.image=image
            se.save()
            userType=usertype()
            userType.user=user
            userType.type="user"
            userType.save()
            
            return HttpResponse(f"<script>alert('Signup Successfull');window.location.href='/loginView/'</script>")          
            
     
