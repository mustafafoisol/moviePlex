from django.conf.urls import url
from . import views


app_name = 'cineplex'

urlpatterns = [
    url(r'^$',views.index,name='index'),
    url(r'^(?P<nothing>[0-9]+)/$', views.detail, name='detail'),
    url(r'^(?P<cinemahall>none)/$', views.cineple, name='cineple'),
    url(r'^cineplexHome/$', views.cineplexHome, name='cineplexHome'),
    url(r'^showtime/$', views.showTime, name='showTime'),
    url(r'^ticketprice/$', views.ticketPrice, name='ticketPrice'),
]
