#urls.py
from django.contrib import admin
from django.urls import path
from myapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    
    path('',views.user_login),
    path('signup/',views.user_signup),
    path('home/',views.home),
    path('login/',views.user_login),
    path('logout/',views.user_logout),
]
