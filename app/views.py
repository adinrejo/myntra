from django.shortcuts import render

# Create your views here.

from django.views import View

class HomeView(View):

    def get(self,request,*args,**kwargs):

        return render(request,'app/home.html')
    
class AboutView(View):

    def get(self,request,*args,**kwargs):

        return render(request,'app/about.html')
    
class ContactView(View):

    def get(self,request,*args,**kwargs):

        return render (request,'app/contact.html')
    
class NavigationView(View):

    def get(self,request,*args,**kwargs):

        return render(request,'app/navigation.html')