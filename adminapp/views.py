from django.shortcuts import render,redirect
from django.http import HttpResponse,JsonResponse
from adminapp.models import Tbl_district,Tbl_bloodgrp,Tbl_location,Tbl_componenet
from guestapp.models import Tbl_bloodcenter,Tbl_login
from donorapp.models import Tbl_bloodrequest
from email.message import EmailMessage
import smtplib
from django.db.models import Count
from django.views.decorators.cache import cache_control

# Create your views here.

def adminhome(request):
    bloodbank = Tbl_bloodcenter.objects.filter(login__status="Accepted")
    return render(request, 'Admin/adminhome.html',{'bloodbank':bloodbank})

def district(request):
    return render(request,'Admin/district.html')

def district_process(request):
    if request.method == "POST":
        dname = request.POST.get("txtdistrict")
        dob = Tbl_district()
        dob.districtname = dname
        if Tbl_district.objects.filter(districtname=dname).exists():
            return HttpResponse("<script>alert('Already exists...');window.location='/adminapp/district';</script>")
        else:
            dob.save()
            return HttpResponse("<script>alert('successfully inserted');window.location='/adminapp/district';</script>")

def deletedistrict(request,district_id):
    dob = Tbl_district.objects.get(district_id=district_id)
    dob.delete()
    return HttpResponse("<script>alert('successfully deleted');window.location='/adminapp/viewdistrict';</script>")

def viewdistrict(request):
    district = Tbl_district.objects.all()
    return render(request, 'Admin/viewdistrict.html',{'district':district}) 

def editdistrict(request, district_id):
    districts = Tbl_district.objects.get(district_id=district_id)
    return render(request,'Admin/editdistrict.html',{'districts':districts})

def editdistrict_process(request, district_id):
    if request.method == "POST":
        dob = Tbl_district.objects.get(district_id=district_id)
        dob.districtname = request.POST.get('txtdistrict')
        dob.save()
        return HttpResponse("<script>alert('successfully updated');window.location='/adminapp/adminhome'</script>")

def bloodgrp(request):
    return render(request,'Admin/bloodgrp.html')

def bloodgrp_process(request):
    if request.method == "POST":
        bgname = request.POST.get("txtbloodgrp")
        bgob = Tbl_bloodgrp()
        bgob.bloodgrp = bgname
        if Tbl_bloodgrp.objects.filter(bloodgrp=bgname).exists():
            return HttpResponse("<script>alert('Already exists...');window.location='/adminapp/bloodgrp';</script>")
        else:
            bgob.save()
            return HttpResponse("<script>alert('successfully inserted');window.location='/adminapp/bloodgrp';</script>")

def viewbloodgrp(request):
    bloodgrp = Tbl_bloodgrp.objects.all()
    return render(request, 'Admin/viewbloodgrp.html',{'bloodgrp':bloodgrp}) 

def deletebloodgrp(request,bloodgrp_id):
    bgob = Tbl_bloodgrp.objects.get(bloodgrp_id=bloodgrp_id)
    bgob.delete()
    return HttpResponse("<script>alert('successfully deleted');window.location='/adminapp/viewbloodgrp';</script>")

def editbloodgrp(request, bloodgrp_id):
    bloodgrp = Tbl_bloodgrp.objects.get(bloodgrp_id=bloodgrp_id)
    return render(request,'Admin/editbloodgrp.html',{'bloodgrp':bloodgrp})

def editbloodgrp_process(request, bloodgrp_id):
    if request.method == "POST":
        dob = Tbl_bloodgrp.objects.get(bloodgrp_id=bloodgrp_id)
        dob.bloodgrp = request.POST.get('txtdistrict')
        dob.save()
        return HttpResponse("<script>alert('successfully updated');window.location='/adminapp/adminhome'</script>")

def location(request):
    districts = Tbl_district.objects.all()
    return render(request,'Admin/location.html',{'districts':districts})

def location_process(request):
    if request.method == "POST":
        districtid = request.POST.get("district_id")
        lname = request.POST.get("txtlocation")
        lob = Tbl_location()
        lob.locationname = lname
        lob.district_id = Tbl_district.objects.get(district_id=districtid)
        if Tbl_location.objects.filter(locationname=lname,district_id=districtid).exists():
            return HttpResponse("<script>alert('Already exists...');window.location='/adminapp/location';</script>")
        else:
            lob.save()
            return HttpResponse("<script>alert('successfully inserted');window.location='/adminapp/location';</script>")

def viewlocation(request):
    districts = Tbl_district.objects.all()
    return render(request, 'Admin/viewlocation.html',{'districts':districts})

def filllocation(request):
    did = int(request.POST.get("did"))
    location = Tbl_location.objects.filter(district_id=did).values()
    return JsonResponse(list(location), safe=False)

def deletelocation(request,locationid):
    lob = Tbl_location.objects.get(location_id=locationid)
    lob.delete()
    return HttpResponse("<script>alert('successfully deleted');window.location='/adminapp/viewlocation';</script>")

def editlocation(request, location_id):
    location = Tbl_location.objects.get(location_id=location_id)
    return render(request,'Admin/editlocation.html',{'location':location})

def editlocation_process(request, location_id):
    if request.method == "POST":
        lob = Tbl_location.objects.get(location_id=location_id)
        lob.locationname = request.POST.get("txtlocation")
        lob.save()
        return HttpResponse("<script>alert('Location successfully updated');window.location='/adminapp/adminhome'</script>")

def component(request):
    return render(request,'Admin/component.html')

def component_process(request):
    if request.method == "POST":
        cname = request.POST.get("txtcomponent")
        cob = Tbl_componenet()
        cob.component = cname
        if Tbl_componenet.objects.filter(component=cname).exists():
            return HttpResponse("<script>alert('Already exists...');window.location='/adminapp/component';</script>")
        else:
            cob.save()
            return HttpResponse("<script>alert('successfully inserted');window.location='/adminapp/component';</script>")

def viewcomponent(request):
    component = Tbl_componenet.objects.all()
    return render(request, 'Admin/viewcomponent.html',{'component':component})

def deletecomponent(request,component_id):
    cob = Tbl_componenet.objects.get(component_id=component_id)
    cob.delete()
    return HttpResponse("<script>alert('successfully deleted');window.location='/adminapp/viewcomponent';</script>")

def editcomponent(request, component_id):
    component = Tbl_componenet.objects.get(component_id=component_id)
    return render(request,'Admin/editcomponent.html',{'component':component})

def editcomponent_process(request, component_id):
    if request.method == "POST":
        cob = Tbl_componenet.objects.get(component_id=component_id)
        cob.component = request.POST.get('txtcomponent')
        cob.save()
        return HttpResponse("<script>alert('successfully updated');window.location='/adminapp/adminhome'</script>")

def viewbloodbank(request):
    bloodbank = Tbl_bloodcenter.objects.filter(login__status="Requested")
    bloodbankaccept = Tbl_bloodcenter.objects.filter(login__status="Accepted")
    bloodbankreject = Tbl_bloodcenter.objects.filter(login__status="Rejected")
    return render(request, 'Admin/viewbloodbank.html',{'bloodbank':bloodbank,'bloodbankaccept':bloodbankaccept,'bloodbankreject':bloodbankreject})

def bloodbankreject(request, loginid):  # FIX: added loginid parameter
    lob = Tbl_login.objects.get(loginid=loginid)
    lob.status = "Rejected"
    bloodbank = Tbl_bloodcenter.objects.get(login=lob)  # FIX: fetch bloodbank from lob
    mailid = bloodbank.email
    lob.save()
    try:
        msg = EmailMessage()
        msg.set_content('Hai Blood Bank Director, Your Blood Bank Registration has been rejected.')
        msg['Subject'] = "Bloodbank Registration Update"
        msg['from'] = 'adwaithraju4@gmail.com'
        msg['To'] = mailid
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login('adwaithraju4@gmail.com', 'hehq kkmw ehfh nalf')
            smtp.send_message(msg)
    except Exception:
        pass
    return HttpResponse("<script>alert('Blood bank has been rejected.');window.location='/adminapp/adminhome';</script>")

def bloodbankaccept(request, loginid):
    lob = Tbl_login.objects.get(loginid=loginid)
    lob.status = "Accepted"
    bloodbank = Tbl_bloodcenter.objects.get(login=lob)
    mailid = bloodbank.email
    lob.save()
    try:
        msg = EmailMessage()
        msg.set_content('Hai Blood Bank Director, Your Blood Bank Registration has been accepted. You can now login to your account.')
        msg['Subject'] = "Bloodbank Registration Accepted"
        msg['from'] = 'adwaithraju4@gmail.com'
        msg['To'] = mailid
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login('adwaithraju4@gmail.com', 'hehq kkmw ehfh nalf')
            smtp.send_message(msg)
    except Exception:
        pass
    return HttpResponse("<script>alert('Blood bank has been accepted.');window.location='/adminapp/adminhome';</script>")

def logout(request):
    request.session.clear()  # FIX: safely clear session
    return redirect('/')

def districtreport(request):
    # Initialize lists for district names (labels) and the count of blood banks (data)
    labels = []
    data = []

    # Query to get the district-wise count of blood banks
    queryset = Tbl_bloodcenter.objects \
        .values('location__district_id', 'location__district_id__districtname') \
        .annotate(total_bloodbanks=Count('bloodbank_id')) \
        .order_by('location__district_id__districtname')

    # Loop through the queryset to append data to the labels and data lists
    for s in queryset:
        labels.append(s['location__district_id__districtname'])  # District name
        data.append(s['total_bloodbanks'])  # Total number of blood banks

    # Render the data in the report.html template
    return render(request, 'Admin/districtreport.html', {
        'labels': labels,
        'data': data,
    })

# def bloodgrpreport(request):
#     # Initialize lists for district names (labels) and the count of blood banks (data)
#     labels = []
#     data = []

#     # Query to get the district-wise count of blood banks
#     queryset = Tbl_bloodrequest.objects \
#         .values('bloodgrp__bloodgrp') \
#         .annotate(total_bloodbanks=Count('request_id')) \
#         .order_by('bloodgrp__bloodgrp')

#     # Loop through the queryset to append data to the labels and data lists
#     for s in queryset:
#         labels.append(s['bloodgrp__bloodgrp'])  # District name
#         data.append(s['total_bloodbanks'])  # Total number of blood banks

#     # Render the data in the report.html template
#     return render(request, 'Admin/bloodgrpreport.html', {
#         'labels': labels,
#         'data': data,
#     })