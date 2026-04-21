from django.shortcuts import render,redirect
from django.http import HttpResponse,JsonResponse
from datetime import date
from guestapp.models import Tbl_login,Tbl_bloodcenter,Tbl_donor
from adminapp.models import Tbl_district,Tbl_location,Tbl_bloodgrp,Tbl_componenet
from donorapp.models import Tbl_bloodrequest,Tbl_donorrequest
from bloodbankapp.models import Tbl_blood
from django.views.decorators.cache import cache_control
from email.message import EmailMessage
import smtplib
from django.views.decorators.cache import cache_control

# Create your views here.

def userindex(request):
    loginid = request.session.get('loginId')
    if loginid:
        return render(request,'Donor/userindex.html')
    else:
        return HttpResponse("<script>alert('Authentication required! Please login first.');window.location='/login';</script>")

def bloodbankviews(request):
    bloodbank = Tbl_bloodcenter.objects.all()
    return render(request, 'Donor/bloodbankviews.html',{'bloodbank':bloodbank})

def bloodbanksview(request):
    bloodbank = Tbl_bloodcenter.objects.all()
    return render(request, 'Donor/bloodbanksview.html',{'bloodbank':bloodbank})

def bloodrequest(request, bloodbank_id):
    blood = Tbl_blood.objects.filter(bloodbank_id=bloodbank_id).select_related('bloodgrp_id')
    component = Tbl_componenet.objects.all()
    return render(request, 'Donor/bloodrequest.html', {'blood': blood, 'bloodbankid': bloodbank_id, 'component':component})

def bloodrequest_process(request):
    if request.method == "POST":
        # Check if loginId exists in the session
        login = request.session.get("loginId")
        if login is None:
            return HttpResponse("<script>alert('You must be logged in to make a request.');window.location='/User/login';</script>")
        rob = Tbl_bloodrequest()
        rob.requireddate = request.POST.get("reqdate")
        rob.requestdate = date.today()
        bloodgrp = request.POST.get("bloodgrp")
        rob.bloodgrpid = Tbl_blood.objects.get(bloodgrp_id=bloodgrp)
        component = request.POST.get("component")
        rob.componentid = Tbl_componenet.objects.get(component_id=component)
        rob.requiredunit = request.POST.get("unit")
        rob.purpose = request.POST.get("purpose")
        
        donor = Tbl_donor.objects.get(login=login)
        rob.donor_id = donor.donor_id
        rob.status = "Requested"
        rob.remark = "NULL"
        mailid = rob.donor.email
        if Tbl_bloodrequest.objects.filter(purpose=request.POST.get("purpose")).exists():
            return HttpResponse("<script>alert('Already exists...');window.location='/User/bloodbankviews';</script>")
        else:
            rob.save()  
            msg = EmailMessage()
            msg.set_content(f'Hai {rob.donor.donorname}, Your Request has been submitted, Please wait for further notifications.')
            msg['Subject'] = "Blood Request Confirmation"
            msg['from'] = 'adwaithraju4@gmail.com'
            msg['To'] = mailid
            with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
                smtp.login('adwaithraju4@gmail.com', 'hehq kkmw ehfh nalf')  
                smtp.send_message(msg)
            return HttpResponse("<script>alert('Your request has been submitted');window.location='/User/bloodbankviews';</script>")

def filllocation(request):
    did = int(request.POST.get("did"))
    location = Tbl_location.objects.filter(district_id=did).values()
    return JsonResponse(list(location), safe=False)
    
def donationregister(request):
    blood = Tbl_bloodgrp.objects.all()
    district = Tbl_district.objects.all()
    return render(request, 'Donor/donationregister.html', {'blood':blood,'district':district})

def donorrequest_process(request):
    if request.method == "POST":
        #return HttpResponse("HAI")
        dob = Tbl_donorrequest()
        dob.requestdate = date.today()
        dob.donatedunit = request.POST.get("unit")
        dob.status = "Requested"
        bloodgrp = request.POST.get("bloodgrp")
        dob.bloodgrp = Tbl_bloodgrp.objects.get(bloodgrp_id=bloodgrp)
        login = request.session.get("loginId")
        donor = Tbl_donor.objects.get(login=login)
        dob.donor_id = donor.donor_id
        bloodbank = request.POST.get("bloodbank")
        dob.bloodbank = Tbl_bloodcenter.objects.get(bloodbank_id=bloodbank)
        mailid = dob.donor.email
        dob.save()
        msg = EmailMessage()
        msg.set_content(f'Hai {dob.donor.donorname}, Thank you for providing blood, we will soon inform you schedule.')
        msg['Subject'] = "Blood Request Confirmation"
        msg['from'] = 'adwaithraju4@gmail.com'
        msg['To'] = mailid
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login('adwaithraju4@gmail.com', 'hehq kkmw ehfh nalf')  
            smtp.send_message(msg)
        return HttpResponse("<script>alert('Your request has been submitted, Please wait for furthur notifications');window.location='/User/userindex';</script>")

def fill_bloodbanks(request):
    location_id = request.POST.get('lid')
    bloodbanks = Tbl_bloodcenter.objects.filter(location=location_id)
    bloodbanks_data = [{'bloodbank_id': b.bloodbank_id, 'bloodbankname': b.bloodbankname} for b in bloodbanks]
    return JsonResponse(bloodbanks_data, safe=False)

def logout(request):
    request.session.clear()
    return redirect('/')

def donationview(request):
    loginid = request.session.get('loginId')
    donation = Tbl_donorrequest.objects.filter(status="Accepted")
    return render(request, 'Donor/donationview.html',{'donation':donation})


