from django.shortcuts import render,redirect
from django.http import HttpResponse,JsonResponse
from guestapp.models import Tbl_login,Tbl_bloodcenter,Tbl_donor
from adminapp.models import Tbl_district,Tbl_location
from email.message import EmailMessage
import smtplib

# Create your views here.
def index(request):
    return render(request,'Guest/index.html')

def login(request):
    return render(request,'Guest/login.html')

def login_process(request):
    if request.method == 'POST':
        username = request.POST.get("username")
        password = request.POST.get("password")
        if Tbl_login.objects.filter(username=username, password=password).exists():
            logindata = Tbl_login.objects.get(username=username, password=password)
            request.session['loginId'] = logindata.loginid
            role = logindata.role
            if role == "admin":
                return redirect('/adminapp/adminhome')
            elif role == 'bloodbank':
                if logindata.status == "Accepted":
                    return redirect('/bloodbank/bloodbankindex')
                else:
                    context = {"error": "Your blood bank account is pending approval or has been rejected."}
                    return render(request, "Guest/login.html", context)
            elif role == 'donor':
                return redirect('/donor/userindex')
        else:
            context = {"error": "Invalid username or password"}
            return render(request, "Guest/login.html", context)

def bloodbankreg(request):
    district = Tbl_district.objects.all()
    return render(request,'Guest/bloodbankreg.html', {'district': district})

def bloodbankreg_process(request):
    if request.method == 'POST':
        username = request.POST.get("txtusername")
        password = request.POST.get("password")
        if Tbl_login.objects.filter(username=username).exists():
            return HttpResponse("<script>alert('Username already exists. Please choose a different username.');window.location='/bloodbankreg';</script>")
        else:
            lob = Tbl_login()
            lob.username = username
            lob.password = password
            lob.role = "bloodbank"
            lob.status = "Requested"
            lob.save()

            bob = Tbl_bloodcenter()
            bob.bloodbankname = request.POST.get("txtbloodbank")
            bob.phone = request.POST.get("txtphone")
            bob.email = request.POST.get("txtmail")
            bob.file = request.FILES["proff"]
            location_id = request.POST.get("location")
            if not location_id or location_id == "0":
                return HttpResponse("<script>alert('Please select a valid district and location.'); window.location='/bloodbankreg';</script>")

            bob.location = Tbl_location.objects.get(location_id=location_id)
            bob.login = lob
            bob.save()

            mailid = bob.email
            try:
                msg = EmailMessage()
                msg.set_content('Hai Blood Bank Director, Your Registration is Submitted. Please wait for Admin approval.')
                msg['Subject'] = "Blood Bank Registration Submitted"
                msg['from'] = 'adwaithraju4@gmail.com'
                msg['To'] = mailid
                with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
                    smtp.login('adwaithraju4@gmail.com', 'hehq kkmw ehfh nalf')
                    smtp.send_message(msg)
            except Exception:
                pass  # Email failure should not block registration

            return HttpResponse("<script>alert('Registration successful! Please wait for Admin approval before logging in.'); window.location='/';</script>")
    else:
        district = Tbl_district.objects.all()
        return render(request, 'Guest/bloodbankreg.html', {'district': district})

def donor(request):
    district = Tbl_district.objects.all()
    return render(request,'Guest/donor.html', {'district': district})

def donor_process(request):
    if request.method == 'POST':
        username = request.POST.get("txtusername")
        password = request.POST.get("password")

        if Tbl_login.objects.filter(username=username).exists():
            return HttpResponse("<script>alert('Username already exists. Please choose a different username.'); window.location='/donor';</script>")
        else:
            lob = Tbl_login()
            lob.username = username
            lob.password = password
            lob.role = "donor"
            lob.status = "Active"  # FIX: status is NOT NULL in DB
            lob.save()

            dob = Tbl_donor()
            dob.donorname = request.POST.get("txtdonor")
            dob.phone = request.POST.get("txtphone")
            dob.email = request.POST.get("txtmail")
            dob.gender = request.POST.get("gender")
            dob.date_of_birth = request.POST.get("dob")
            dob.idproof = request.FILES["proff"]
            dob.lastdonationdate = request.POST.get("lastdonatedate")
            location_id = request.POST.get("location")
            if not location_id or location_id == "0":
                return HttpResponse("<script>alert('Please select a valid district and location.'); window.location='/donor';</script>")

            dob.location = Tbl_location.objects.get(location_id=location_id)
            dob.login = lob
            dob.save()

            mailid = dob.email
            try:
                msg = EmailMessage()
                msg.set_content(f'Hai {dob.donorname}, Your Registration is successful. You can now login to your account.')
                msg['Subject'] = "Donor Registration Successful"
                msg['from'] = 'adwaithraju4@gmail.com'
                msg['To'] = mailid
                with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
                    smtp.login('adwaithraju4@gmail.com', 'hehq kkmw ehfh nalf')
                    smtp.send_message(msg)
            except Exception:
                pass  # Email failure should not block registration

            return HttpResponse("<script>alert('Registration successful! You can now login.'); window.location='/login';</script>")
    else:
        district = Tbl_district.objects.all()
        return render(request, 'Guest/donor.html', {'district': district})

def logout(request):
    request.session.clear()  # FIX: safely clear all session keys
    return redirect('/')

def appoinment_redirect(request):
    return redirect('/login')
