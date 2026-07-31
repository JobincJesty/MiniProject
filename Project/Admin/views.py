from django.shortcuts import render,redirect
from Admin.models import *
from User.models import *

def HomePage(request):
    return render(request,"Admin/HomePage.html")

def District(request):
    disdata=tbl_district.objects.all()
    if request.method == "POST":
        disname = request.POST.get("name")
        tbl_district.objects.create(district_name=disname)
        return redirect('Admin:District')
    else:
        return render(request,"Admin/District.html",{"dis":disdata})

def deletedis(request,did):
    tbl_district.objects.get(id=did).delete()
    return redirect('Admin:District')

def editdis(request,eid):
    data=tbl_district.objects.get(id=eid)
    if request.method=='POST':
        districtname=request.POST.get("name")
        data.district_name=districtname
        data.save()
        return redirect('Admin:District')
    else:
        return render(request,"Admin/District.html",{"dised":data})

def Category(request):
    catdata=tbl_category.objects.all()
    if request.method == "POST":
        catname = request.POST.get("cname")
        tbl_category.objects.create(category_name=catname)
        return redirect('Admin:Category')
    else:
        return render(request,"Admin/Category.html",{"cat":catdata})

def deletecat(request,did):
    tbl_category.objects.get(id=did).delete()
    return redirect('Admin:Category')

def editcat(request,eid):
    data=tbl_category.objects.get(id=eid)
    if request.method=='POST':
        categoryname=request.POST.get("cname")
        data.category_name=categoryname
        data.save()
        return redirect('Admin:Category')       
    else:
        return render(request,"Admin/Category.html",{"cated":data})


def AdminRegistration(request):
    admindata=tbl_admin.objects.all()
    if request.method == "POST":
        adminname = request.POST.get("admname")
        adminemail = request.POST.get("admemail")
        adminpassword = request.POST.get("admpassword")
        tbl_admin.objects.create(admin_name=adminname,admin_email=adminemail,admin_password=adminpassword)
        return redirect('Admin:AdminRegistration')
    else:
        return render(request,"Admin/AdminRegistration.html",{"adm":admindata})
        
def deleteadmin(request,did):
    tbl_admin.objects.get(id=did).delete()
    return redirect('Admin:AdminRegistration')

def editadmin(request,eid):
    data=tbl_admin.objects.get(id=eid)
    if request.method=='POST':
        adminname=request.POST.get("admname")
        adminemail=request.POST.get("admemail")
        adminpassword=request.POST.get("admpassword")
        data.admin_name=adminname
        data.admin_email=adminemail
        data.admin_password=adminpassword
        data.save()
        return redirect('Admin:AdminRegistration')       
    else:
        return render(request,"Admin/AdminRegistration.html",{"admed":data})

def Tags(request):
    tagdata=tbl_tags.objects.all()
    catdata=tbl_category.objects.all()
    if request.method=="POST":
        catid=tbl_category.objects.get(id=request.POST.get("sel_category"))
        tgname=request.POST.get("tagname")
        tbl_tags.objects.create(tag_name=tgname,category=catid)
        return redirect('Admin:Tags')
    else:
        return render(request,"Admin/Tags.html",{"cat":catdata,"tag":tagdata})    

def deletetag(request,did):
    tbl_tags.objects.get(id=did).delete()
    return redirect('Admin:Tags')  

def edittag(request,eid):
    data=tbl_tags.objects.get(id=eid)
    catdata=tbl_category.objects.all()
    if request.method=="POST":
        catid=tbl_category.objects.get(id=request.POST.get("sel_category"))
        tgname=request.POST.get("tagname")
        data.tag_name=tgname
        data.category=catid
        data.save()
        return redirect('Admin:Tags')
    else:
        return render(request,"Admin/Tags.html",{"cat":catdata,"taged":data})

def Viewcomplaint(request):
    data=tbl_complaint.objects.all()
    if request.method=='POST':
        return redirect('Admin:Reply')
    else:
        return render(request,"Admin/Viewcomplaint.html",{"comp":data})

def Reply(request,rid):
    data=tbl_complaint.objects.get(id=rid)  
    if request.method=='POST':
        reply=request.POST.get("reply")
        data.comp_reply=reply
        data.comp_status=1
        data.save()
        return redirect('Admin:Repliedcomplaints')
    else:
        return render(request,"Admin/Reply.html") 

def Repliedcomplaints(request):
    data=tbl_complaint.objects.all()
    return render(request,"Admin/Repliedcomplaints.html",{"repcomp":data})  