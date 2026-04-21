from django.shortcuts import render,redirect
from django.http import HttpResponse,JsonResponse
from guestapp.models import Tbl_login,Tbl_bloodcenter,Tbl_donor
from adminapp.models import Tbl_district,Tbl_location,Tbl_bloodgrp
from bloodbankapp.models import Tbl_blood
from donorapp.models import Tbl_bloodrequest,Tbl_donorrequest
from datetime import timedelta,date
from email.message import EmailMessage
import smtplib
from django.db.models import Count
from django.utils.dateparse import parse_date
import xlwt
from django.views.decorators.cache import cache_control

# Create your views here.

def bloodbankindex(request):
    loginid =request.session.get('loginId')
    if loginid:
        return render(request,'Bloodbank/bloodbankindex.html')
    else:
        return HttpResponse("<script>alert('Please login first');window.location='/login';</script>")

def blood(request):
    bloodgrp = Tbl_bloodgrp.objects.all()
    return render(request, 'Bloodbank/blood.html',{'bloodgrp':bloodgrp})

def blood_process(request):
    if request.method == "POST":
        # return HttpResponse("hai")
        bloodgrpid = request.POST.get("bloodgrp")
        stock_to_add = request.POST.get("stock")
        blood_group = Tbl_bloodgrp.objects.get(bloodgrp_id=bloodgrpid)
        login = request.session.get("loginId")
        bloodbank = Tbl_bloodcenter.objects.get(login=login)
        existing_blood = Tbl_blood.objects.filter(bloodbank_id=bloodbank, bloodgrp_id=blood_group).first()
        if existing_blood:
            existing_blood.stock += int(stock_to_add)
            existing_blood.save()
            return HttpResponse("<script>alert('The Stock has been updated, Please check the inventory');window.location='/Bloodbank/bloodbankindex';</script>")
        else:
            bob = Tbl_blood()
            bob.bloodgrp_id = blood_group
            bob.bloodbank_id = bloodbank
            bob.stock = stock_to_add
            bob.save()
            return HttpResponse("<script>alert('The stock has been added to the inventory, Please check');window.location='/Bloodbank/bloodbankindex';</script>")
    elif request.method == "GET":
        return render(request, "blood_process_form.html")
    else:
        return HttpResponse("<script>alert('Invalid request method.');window.location='/Bloodbank/bloodbankindex';</script>")

def viewrequest(request):
    loginid =request.session.get('loginId')
    if loginid:
        blood = Tbl_bloodrequest.objects.filter(status="Requested")
        return render(request, 'Bloodbank/viewrequest.html',{'blood':blood})

def requestaccept(request, requestid):
    loginid =request.session.get('loginId')
    if loginid:
        rob = Tbl_bloodrequest.objects.get(request_id=requestid)
        rob.status = "Accepted"  
        bloodgrp = rob.bloodgrpid.bloodgrp_id
        units = rob.requiredunit
        bob = Tbl_blood.objects.get(bloodgrp_id=bloodgrp)
        bob.stock -= units
        mailid = rob.donor.email
        bob.save()
        rob.save()
        msg = EmailMessage()
        msg.set_content(f'Hai {rob.donor.donorname}, Your Request has been accepted the item will be delivered to you on time.')
        msg['Subject'] = "Blood Request Confirmation"
        msg['from'] = 'adwaithraju4@gmail.com'
        msg['To'] = mailid
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login('adwaithraju4@gmail.com', 'hehq kkmw ehfh nalf')  
            smtp.send_message(msg)
        return HttpResponse("<script>alert('Your request has been accepted, the blood will be delivered to you on time.');window.location='/Bloodbank/bloodbankindex';</script>")

def requestreject(request, requestid):
    loginid =request.session.get('loginId')
    if loginid:
        rob = Tbl_bloodrequest.objects.get(request_id=requestid)
        rob.status = "Rejected"
        rob.remark = "We are sorry, the stock you ask would not be available."
        mailid = rob.donor.email
        rob.save()
        msg = EmailMessage()
        msg.set_content(f'Sorry {rob.donor.donorname}, we cannot fulfill your request as our inventory lack the items your requested, Please contact us if you need anuthing in the future .')
        msg['Subject'] = "Blood Request Confirmation"
        msg['from'] = 'adwaithraju4@gmail.com'
        msg['To'] = mailid
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login('adwaithraju4@gmail.com', 'hehq kkmw ehfh nalf')  
            smtp.send_message(msg)
        return HttpResponse("<script>alert('We are sorry, the stock you ask would not be available.');window.location='/Bloodbank/bloodbankindex';</script>")

def acceptedrequest(request):
    blood = Tbl_bloodrequest.objects.filter(status="Accepted")
    return render(request, 'Bloodbank/acceptedrequest.html',{'blood':blood})

def rejectedrequest(request):
    blood = Tbl_bloodrequest.objects.filter(status="Rejected")
    return render(request, 'Bloodbank/rejectedrequest.html',{'blood':blood})

def donationview(request):
    donation = Tbl_donorrequest.objects.filter(status="Requested")
    return render(request, 'Bloodbank/donationview.html',{'donation':donation})

def acceptdonation(request):
    if request.method == "POST":
        requestid = request.POST.get("reqid")
        rob = Tbl_donorrequest.objects.get(drequest_id=requestid)
        if request.POST.get('btn') == 'Accept':
            #return HttpResponse("hai")
            rob.status = "Accepted"
            rob.remark = request.POST.get("remark")
            rob.donateddate = request.POST.get("Scedule")
            mailid = rob.donor.email
            rob.save()
            msg = EmailMessage()
            msg.set_content(f'Hai {rob.donor.donorname}, Your request is accepted please come to provide blood on the date given below.'
            f'Scheduled Date: {rob.donateddate}')
            msg['Subject'] = "Blood Request Confirmation"
            msg['from'] = 'adwaithraju4@gmail.com'
            msg['To'] = mailid
            with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
                smtp.login('adwaithraju4@gmail.com', 'hehq kkmw ehfh nalf')  
                smtp.send_message(msg)
            return HttpResponse("<script>alert('Thank You for donating blood for our blood bank.');window.location='/Bloodbank/bloodbankindex';</script>")
        elif request.POST.get('btn') == 'Reject':
            rob.status = "Rejected"
            rob.remark = request.POST.get("remark")
            rob.donateddate = request.POST.get("Scedule")
            rob.save()
            msg = EmailMessage()
            msg.set_content(f'Hai {rob.donor.donorname}, Thank you for your thought but, but we kindly refuse your goodwill this time.')
            msg['Subject'] = "Blood Request Confirmation"
            msg['from'] = 'adwaithraju4@gmail.com'
            msg['To'] = mailid
            with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
                smtp.login('adwaithraju4@gmail.com', 'hehq kkmw ehfh nalf')  
                smtp.send_message(msg)
            return HttpResponse("<script>alert('Donation request has been rejected.');window.location='/Bloodbank/bloodbankindex';</script>")

def donationdetails(request, requestid):
    req = Tbl_donorrequest.objects.get(drequest_id=requestid)
    return render(request, 'Bloodbank/donationdetails.html',{'req':req})

def donationaccept(request):
    req = Tbl_donorrequest.objects.filter(status="Accepted")
    return render(request, 'Bloodbank/donationaccept.html',{'req':req})

def donationreject(request):
    req = Tbl_donorrequest.objects.filter(status="Rejected")
    return render(request, 'Bloodbank/donationreject.html',{'req':req})

def notifications(request):
    today = date.today()
    requestdetails = Tbl_bloodrequest.objects.filter(requireddate__gt=today)  # Fetch only future auctions
    return render(request, 'Bloodbank/notifications.html', {'requestdetails': requestdetails, 'today': today})

# def demo(request):
#     return render(request,'Bloodbank/demo.html')

def logout(request):
    request.session.clear()
    return redirect('/')

def bloodgrpreport(request):
    queryset = Tbl_bloodrequest.objects \
        .values('bloodgrpid') \
        .annotate(request_count=Count('request_id')) \
        .order_by('-request_count') 
    result = []
    for entry in queryset:
        bloodgrp_id = entry['bloodgrpid']
        request_count = entry['request_count']
        blood_group = Tbl_bloodgrp.objects.get(bloodgrp_id=bloodgrp_id).bloodgrp
        result.append({
            'blood_group': blood_group,
            'request_count': request_count
        })
    return render(request, 'Bloodbank/bloodgrpreport.html', {
        'result': result,
    })

def datewiserequest(request):
    from_date = request.GET.get('from_date', None)
    to_date = request.GET.get('to_date', None)
    blood_requests = Tbl_bloodrequest.objects.none()
    if from_date and to_date:
        from_date = parse_date(from_date)
        to_date = parse_date(to_date)
        blood_requests = Tbl_bloodrequest.objects.filter(requestdate__range=[from_date, to_date])
    return render(request, 'Bloodbank/datewiserequest.html', {
        'blood_requests': blood_requests,
        'from_date': from_date,
        'to_date': to_date,
    })

def blood_request_excel(request):
    from_date_str = request.GET.get('from_date', None)
    to_date_str = request.GET.get('to_date', None)
    blood_requests = Tbl_bloodrequest.objects.all()

    if from_date_str and to_date_str:
        from_date = parse_date(from_date_str)
        to_date = parse_date(to_date_str)
        blood_requests = blood_requests.filter(requestdate__range=[from_date, to_date])

    response = HttpResponse(content_type='application/ms-excel')
    response['Content-Disposition'] = 'attachment; filename="blood_request_report.xls"'

    wb = xlwt.Workbook(encoding='utf-8')
    ws = wb.add_sheet('Blood Request Report')
    columns = ['Sl No', 'Request ID', 'Request Date', 'Required Date', 'Required Units', 'Purpose', 'Status', 'Remark']
    row_num = 0

    for col_num, column_title in enumerate(columns):
        ws.write(row_num, col_num, column_title)

    for request in blood_requests:
        row_num += 1
        ws.write(row_num, 0, row_num) 
        ws.write(row_num, 1, request.request_id)
        ws.write(row_num, 2, request.requestdate)
        ws.write(row_num, 3, request.requireddate)
        ws.write(row_num, 4, request.requiredunit)
        ws.write(row_num, 5, request.purpose)
        ws.write(row_num, 6, request.status)
        ws.write(row_num, 7, request.remark)

    wb.save(response)
    return response

def bloodrequestreport(request):
    return render(request, 'Bloodbank/bloodrequestreport.html')

def donationrequestreport(request):
    from_date = request.GET.get('from_date', None)
    to_date = request.GET.get('to_date', None)
    donation_requests = Tbl_donorrequest.objects.none()
    if from_date and to_date:
        from_date = parse_date(from_date)
        to_date = parse_date(to_date)
        donation_requests = Tbl_donorrequest.objects.filter(requestdate__range=[from_date, to_date])
    return render(request, 'Bloodbank/donationrequestreport.html', {
        'donation_requests': donation_requests,
        'from_date': from_date,
        'to_date': to_date,
    })

def donation_request_excel(request):
    from_date_str = request.GET.get('from_date', None)
    to_date_str = request.GET.get('to_date', None)
    
    # Filter the donation requests based on the date range (if provided)
    donation_requests = Tbl_donorrequest.objects.all()

    if from_date_str and to_date_str:
        from_date = parse_date(from_date_str)
        to_date = parse_date(to_date_str)
        donation_requests = donation_requests.filter(requestdate__range=[from_date, to_date])

    # Prepare the HTTP response for Excel file download
    response = HttpResponse(content_type='application/ms-excel')
    response['Content-Disposition'] = 'attachment; filename="donation_request_report.xls"'

    # Create the workbook and sheet
    wb = xlwt.Workbook(encoding='utf-8')  # Change encoding to 'utf-8'
    ws = wb.add_sheet('Donation Request Report')

    # Define column titles
    columns = ['Sl No', 'Request ID', 'Request Date', 'Scheduled Date', 'Status']

    # Write the column titles to the first row
    for col_num, column_title in enumerate(columns):
        ws.write(0, col_num, column_title)

    # Write the data rows to the Excel sheet
    for row_num, request in enumerate(donation_requests, start=1):  # Start from row 1 (after the header)
        ws.write(row_num, 0, row_num)  # Serial number
        ws.write(row_num, 1, request.request_id)
        ws.write(row_num, 2, request.requestdate.strftime('%Y-%m-%d') if request.requestdate else '')  # Format date
        ws.write(row_num, 3, request.donateddate.strftime('%Y-%m-%d') if request.donateddate else '')  # Format date
        ws.write(row_num, 4, request.status)

    # Save the workbook to the response object to download
    wb.save(response)
    return response

from django.db.models import Count

def districtrequestreport(request):
    # Initialize lists for district names (labels) and the count of blood requests (data)
    labels = []
    data = []

    # Query to get the district-wise count of blood requests based on donor's location
    queryset = Tbl_bloodrequest.objects \
        .values('donor__location__district_id', 'donor__location__district_id__districtname') \
        .annotate(total_bloodrequests=Count('request_id')) \
        .order_by('donor__location__district_id__districtname')

    # Loop through the queryset to append data to the labels and data lists
    for s in queryset:
        labels.append(s['donor__location__district_id__districtname'])  # District name
        data.append(s['total_bloodrequests'])  # Total number of blood requests

    # Render the data in the report.html template
    return render(request, 'Bloodbank/districtrequestreport.html', {
        'labels': labels,
        'data': data,
    })

