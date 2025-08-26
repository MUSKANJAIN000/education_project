from django.shortcuts import render,redirect
from adminapp.models import course,batch
import datetime
from django.contrib import messages
from . import models
from django.contrib.auth import logout
from django.http import HttpResponse
from educationproject.models import mstuser

def sessioncheckstudent_middleware(get_response):
 def middleware(request):
    if request.path=='/studentapp/' or request.path=='/studentapp/addmission/' or  request.path=='/studentapp/batchlist2/'  or  request.path=='/studentapp/studenthome/' or  request.path=='/studentapp/courselis2/'  or  request.path=='/studentapp/success/' or  request.path=='/studentapp/updateprofile/':

      if "emailid" not in request.session:  
            response=redirect('/login/')
      else:
            response=get_response(request)
    else:
        response=get_response(request)
    return response
 return middleware 


# Create your views here.
def studenthome(request):
    # for session fetch 
    emailid=request.session.get("emailid")
    role=request.session.get("role")
    return render(request,"studenthome.html",{"emailid":emailid,"role":role})


def courselist2(request):
    result=course.objects.all()
    return render(request,'courselist2.html',{"result":result})

def batchlist2(request):
    result=batch.objects.filter(batchstatus=1)
    return render(request,"batchlist2.html",{"result":result})
    

def admision(request):
    if request.method == "GET":
        batchid = request.GET.get("batchid")
        res = batch.objects.filter(batchid=batchid)
        return render(request, "admision.html", {"res": res})
    else:
        batchid = request.POST.get("batchid")
        batchtitle=request.POST.get('batchtitle')
        batchtime=request.POST.get('batchtime')
        facultyname=request.POST.get('facultyname')
        
        # Form se admission date lena
        admision_date_str = request.POST.get("admisiondate")  
        admisiondate = datetime.datetime.strptime(admision_date_str, "%Y-%m-%d").date()
        
        # Validation: past date allowed nahi
        if admisiondate < datetime.date.today():
            messages.error(request, "Admision date cannot be in the past!")
            return redirect(f"/studenthome/admision/?batchid={batchid}")

        # Save
        res = models.Admision(batchid=batchid, admisiondate=admisiondate,facultyname=facultyname,batchtitle=batchtitle,batchtime=batchtime)
        res.save()
        return redirect("/studenthome/success/")
    

def success(request):
    return render(request,"success.html")

def updateprofile(request):
    if request.method=="GET":
        emailid=request.session.get("emailid")
        res=mstuser.objects.filter(emailid=emailid)
        return render(request,"updateprofile.html",{"res":res})
    else:
        name=request.POST.get("name")
        gender=request.POST.get("gender")
        mobile=request.POST.get("mobile")
        address=request.POST.get("address")
        city=request.POST.get("city")
        pwd=request.POST.get("pwd")
        emailid=request.POST.get("emailid")
        obj=mstuser.objects.filter(emailid=emailid).update(name=name,mobile=mobile,address=address,pwd=pwd,gender=gender,city=city)
        # obj.save()
        return redirect("/studenthome/")
    

def studentlogout(request):
    logout (request)
    return redirect("http://localhost:8000")