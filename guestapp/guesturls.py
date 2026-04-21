from django.urls import path
from guestapp import views

urlpatterns = [
    #path('admin/', admin.site.urls),
    path('', views.index, name="index"),
    path('login', views.login, name="login"),
    path('logout', views.logout, name="logout"),
    path('login_process', views.login_process, name="login_process"),
    path('bloodbankreg', views.bloodbankreg, name="bloodbankreg"),
    path('bloodbankreg_process', views.bloodbankreg_process, name="bloodbankreg_process"),
    path('donor', views.donor, name="donor"),
    path('donor_process', views.donor_process, name="donor_process"),
    path('appoinment.html', views.appoinment_redirect, name="appoinment_redirect"),
]