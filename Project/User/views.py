from django.shortcuts import render,redirect
from User.models import *
from Guest.models import *
from datetime import datetime
from django.http import JsonResponse
from django.db.models import Q

def HomePage(request):
    return render(request,"User/HomePage.html")

def Editprofile(request):
    data=tbl_user.objects.get(id=request.session['uid'])
    if request.method=='POST':
        uname=request.POST.get('txtname')
        uemail=request.POST.get('txtemail')
        ucontact=request.POST.get('txtcontactno')
        data.user_name=uname
        data.user_email=uemail
        data.user_contact=ucontact
        data.save()
        return redirect('User:Myprofile')
    else:
        return render(request,"User/Editprofile.html",{'profeddata':data})

def Myprofile(request):
    data=tbl_user.objects.get(id=request.session['uid'])
    return render(request,"User/Myprofile.html",{'user':data})

def Changepassword(request):
    data=tbl_user.objects.get(id=request.session['uid'])
    dbpass=data.user_password
    if request.method=='POST':
        oldpass=request.POST.get('txtoldpassword')
        newpass=request.POST.get('txtnewpassword')
        confirmpass=request.POST.get('txtconfirmpassword')  
        if dbpass==oldpass:
            if newpass==confirmpass:
                data.user_password=newpass
                data.save()
                return render(request,"User/Changepassword.html",{'msg1':'Password updated'})
            else:
                return render(request,"User/Changepassword.html",{'msg':'Password does not match'})
        else:
            return render(request,"User/Changepassword.html",{'msg':'Incorrect current password '})
    else:
        return render(request,"User/Changepassword.html")

def Tool(request):
    data=tbl_tool.objects.filter(user=request.session['uid'])
    userid=tbl_user.objects.get(id=request.session['uid'])
    if request.method=='POST':
        tname=request.POST.get('txttoolname')
        tdetails=request.POST.get('txtdetails')
        tppd=request.POST.get('txtprice')
        tbl_tool.objects.create(tool_name=tname,tool_details=tdetails,tool_priceperday=tppd,user=userid)
        return redirect('User:Tool')
    else:
        return render(request,"User/Tool.html",{'tool':data})

def deletetool(request,did):
    tbl_tool.objects.get(id=did).delete()
    return redirect('User:Tool')

def edittool(request,eid):
    data=tbl_tool.objects.get(id=eid)
    if request.method=='POST':
        tname=request.POST.get('txttoolname')
        tdetails=request.POST.get('txtdetails')
        tppd=request.POST.get('txtprice')
        data.tool_name=tname
        data.tool_details=tdetails
        data.tool_priceperday=tppd
        data.save()
        return redirect('User:Tool')
    else:
        return render(request,"User/Tool.html",{'tooled':data})

def Gallery(request,tid):
    data=tbl_tool.objects.get(id=tid)
    if request.method=='POST':
        file=request.FILES.get('btnfile')
        tbl_gallery.objects.create(gallery_file=file,tool_id=data)
        return redirect('User:Gallery',tid)
    else:
        return render(request,"User/Gallery.html")

def Complaint(request):
    userid=tbl_user.objects.get(id=request.session['uid'])
    data=tbl_complaint.objects.all()
    if request.method=='POST':
        title=request.POST.get('txttitle')
        content=request.POST.get('txtcontent')
        tbl_complaint.objects.create(comp_title=title,comp_content=content,user=userid)
        return redirect('User:Complaint')
    else:
        return render(request,"User/Complaint.html",{'comp':data})

def Viewtools(request):
    ar=[1,2,3,4,5]
    parry=[]
    avg=0
    data=tbl_tool.objects.filter().exclude(user=request.session["uid"])
    for i in data:
        tot=0
        ratecount=tbl_rating.objects.filter(tool=i.id).count()
        if ratecount>0:
            ratedata=tbl_rating.objects.filter(tool=i.id)
            for j in ratedata:
                tot=tot+j.rating_data
                avg=tot//ratecount
                #print(avg)
            parry.append(avg)
        else:
            parry.append(0)
    datas=zip(data,parry)
    return render(request,"User/Viewtools.html",{"tool":datas,"ar":ar})

def Rentdetails(request,tid):
    data=tbl_tool.objects.get(id=tid)
    userid=tbl_user.objects.get(id=request.session['uid'])
    amount = data.tool_priceperday
    if request.method=='POST':
        fromdate_str = request.POST.get('from_date')
        todate_str = request.POST.get('to_date')
        fromdate = datetime.strptime(fromdate_str, '%Y-%m-%d')
        todate = datetime.strptime(todate_str, '%Y-%m-%d')
        diff = todate - fromdate
        total = int(amount) * int(diff.days)
        tbl_renttool.objects.create(rent_tool_fromdate=fromdate,rent_tool_todate=todate,user=userid,tool=data,rent_tool_price=total)
        return redirect('User:Rentdetails',tid)
    else:
        return render(request,"User/Rentdetails.html",{"amount":amount})

def bookmark(request,tid):
    data=tbl_tool.objects.get(id=tid)
    tbl_bookmark.objects.create(tool=data,user=tbl_user.objects.get(id=request.session['uid']))
    return redirect('User:Viewbookmarks')

def Viewbookmarks(request):
    data=tbl_bookmark.objects.filter(user=request.session['uid'])
    return render(request,"User/Viewbookmarks.html",{"bmark":data})

def deletebookmark(request,did):
    tbl_bookmark.objects.get(id=did).delete()
    return redirect('User:Viewbookmarks')

def Mybooking(request):
    data=tbl_renttool.objects.filter(user=request.session['uid'])
    return render(request,"User/Mybooking.html",{"book":data})

def Viewbooking(request):
    data=tbl_renttool.objects.filter(tool__user=request.session['uid'])
    return render(request,"User/Viewbooking.html",{"book":data})

def acceptbooking(request,acc_id):
    data=tbl_renttool.objects.get(id=acc_id)
    data.rent_tool_status=1
    data.save()
    return redirect('User:Viewbooking')
        

def rejectbooking(request,rej_id):
    data=tbl_renttool.objects.get(id=rej_id)
    data.rent_tool_status=2
    data.save()
    return redirect('User:Viewbooking')

def rating(request,mid):
    parray=[1,2,3,4,5]
    mid=mid
    
    counts=0
    counts=stardata=tbl_rating.objects.filter(tool=mid).count()
    if counts>0:
        res=0
        stardata=tbl_rating.objects.filter(tool=mid).order_by('-rating_datetime')
        for i in stardata:
            res=res+i.rating_data
        avg=res//counts
        return render(request,"User/Rating.html",{'mid':mid,'data':stardata,'ar':parray,'avg':avg,'count':counts})
    else:
         return render(request,"User/Rating.html",{'mid':mid})

def ajaxstar(request):
    parray=[1,2,3,4,5]
    rating_data=request.GET.get('rating_data')
    user_id=tbl_user.objects.get(id=request.session['uid'])
    rating_review=request.GET.get('rating_review')
    pid=request.GET.get('pid')
    # wdata=tbl_booking.objects.get(id=pid)
    tbl_rating.objects.create(user=user_id,rating_review=rating_review,rating_data=rating_data,tool=tbl_tool.objects.get(id=pid))
    stardata=tbl_rating.objects.filter(tool=pid).order_by('-rating_datetime')
    return render(request,"User/AjaxRating.html",{'data':stardata,'ar':parray})

def starrating(request):
    r_len = 0
    five = four = three = two = one = 0
    # cdata = tbl_booking.objects.get(id=request.GET.get("pdt"))
    rate = tbl_rating.objects.filter(tool=request.GET.get("pdt"))
    ratecount = tbl_rating.objects.filter(tool=request.GET.get("pdt")).count()
    for i in rate:
        if int(i.rating_data) == 5:
            five = five + 1
        elif int(i.rating_data) == 4:
            four = four + 1
        elif int(i.rating_data) == 3:
            three = three + 1
        elif int(i.rating_data) == 2:
            two = two + 1
        elif int(i.rating_data) == 1:
            one = one + 1
        else:
            five = four = three = two = one = 0
        # print(i.rating_data)
        # r_len = r_len + int(i.rating_data)
    # rlen = r_len // 5
    # print(rlen)
    result = {"five":five,"four":four,"three":three,"two":two,"one":one,"total_review":ratecount}
    return JsonResponse(result)


def chatpage(request,id):
    user  = tbl_user.objects.get(id=id)
    return render(request,"User/Chat.html",{"user":user})

def ajaxchat(request):
    from_user = tbl_user.objects.get(id=request.session["uid"])
    to_user = tbl_user.objects.get(id=request.POST.get("tid"))
    tbl_chat.objects.create(chat_content=request.POST.get("msg"),chat_time=datetime.now(),user_from=from_user,user_to=to_user,chat_file=request.FILES.get("file"))
    return render(request,"User/Chat.html")

def ajaxchatview(request):
    tid = request.GET.get("tid")
    user = tbl_user.objects.get(id=request.session["uid"])
    chat_data = tbl_chat.objects.filter((Q(user_from=user) | Q(user_to=user)) & (Q(user_from=tid) | Q(user_to=tid))).order_by('chat_time')
    return render(request,"User/ChatView.html",{"data":chat_data,"tid":int(tid)})

def clearchat(request):
    tbl_chat.objects.filter(Q(user_from=request.session["uid"]) & Q(user_to=request.GET.get("tid")) | (Q(user_from=request.GET.get("tid")) & Q(user_to=request.session["uid"]))).delete()
    return render(request,"User/ClearChat.html",{"msg":"Chat Deleted Sucessfully...."})

def haversine(lat1, lon1, lat2, lon2):
    """
    Calculate the Haversine distance between two latitude-longitude points.
    """
    # Earth radius in kilometers
    R = 6371.0
    
    # Convert latitude and longitude from degrees to radians
    lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])
    
    # Difference in coordinates
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    
    # Haversine formula
    a = math.sin(dlat / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2) ** 2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    
    # Distance in kilometers
    distance = R * c
    return distance

def calculate_and_sort_distances(primary_location, other_locations):
    """
    Calculate distances from the primary location to other locations,
    and return a sorted list of distances with their corresponding points.
    """
    distances = []
    primary_lat, primary_lon = primary_location
    
    for loc in other_locations:
        lat, lon = loc
        distance = haversine(primary_lat, primary_lon, lat, lon)
        distances.append({"distance": round(distance, 2), "location": {"latitude": lat, "longitude": lon}})
    
    # Sort by distance
    distances.sort(key=lambda x: x["distance"])
    return distances