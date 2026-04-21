from django.urls import path
from donorapp import views

urlpatterns = [
    #path('admin/', admin.site.urls),
    path('userindex', views.userindex, name="userindex"),
    path('bloodrequest//<bloodbank_id>/', views.bloodrequest, name="bloodrequest"),
    path('bloodbankviews', views.bloodbankviews, name="bloodbankviews"),
    path('bloodrequest_process', views.bloodrequest_process, name="bloodrequest_process"),
    path('donationregister', views.donationregister, name="donationregister"),
    path('filllocation', views.filllocation, name="filllocation"),
    path('fill_bloodbanks', views.fill_bloodbanks, name="fill_bloodbanks"),
    path('donorrequest_process', views.donorrequest_process, name="donorrequest_process"),
    path('logout', views.logout, name="logout"),
    path('bloodbanksview', views.bloodbanksview, name="bloodbanksview"),
    path('donationview', views.donationview, name="donationview"),
]