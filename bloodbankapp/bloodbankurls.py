from django.urls import path
from bloodbankapp import views

urlpatterns = [
    path('bloodbankindex', views.bloodbankindex, name="bloodbankindex"),
    path('blood', views.blood, name="blood"),
    path('blood_process', views.blood_process, name="blood_process"),
    path('viewrequest', views.viewrequest, name="viewrequest"),
    path('requestaccept/<requestid>', views.requestaccept, name="requestaccept"),
    path('requestreject/<requestid>', views.requestreject, name="requestreject"),
    path('acceptedrequest', views.acceptedrequest, name="acceptedrequest"),
    path('rejectedrequest', views.rejectedrequest, name="rejectedrequest"),
    path('donationview', views.donationview, name="donationview"),
    path('acceptdonation', views.acceptdonation, name="acceptdonation"),
    path('donationdetails/<requestid>', views.donationdetails, name="donationdetails"),
    path('donationaccept', views.donationaccept, name="donationaccept"),
    path('donationreject', views.donationreject, name="donationreject"),
    path('notifications', views.notifications, name="notifications"),
    # path('viewuprequest', views.viewuprequest, name="viewuprequest"),
    # path('demo', views.demo, name="demo"),
    path('bloodgrpreport', views.bloodgrpreport, name="bloodgrpreport"),
    path('datewiserequest', views.datewiserequest, name="datewiserequest"),
    path('blood_request_excel', views.blood_request_excel, name="blood_request_excel"), 
    path('bloodrequestreport', views.bloodrequestreport, name="bloodrequestreport"),
    path('donationrequestreport', views.donationrequestreport, name="donationrequestreport"),
    path('donation_request_excel', views.donation_request_excel, name="donation_request_excel"),
    path('districtrequestreport', views.districtrequestreport, name="districtrequestreport"),
]