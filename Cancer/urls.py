from django.contrib import admin
from django.urls import path
from . import views
# path(url,view_func, url_name)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('home', views.home, name="Home Page"),
    path('about', views.about, name="About Page"),
    path('contact', views.contact, name="Contact Page"),
    path('', views.base, name="Base"),
]
