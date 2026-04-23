from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader


def index(request):
    #template = loader.get_template('cineplex/index.html')
    #'C:\Users\Foisol\Desktop\moviePlex\startbootstrap - heroic - features - gh - pages'
    context = { 'a':'b','c':'d' }
    return render(request,'cineplex/homepage.html',context)


def detail(request,nothing):
    url = '/cineplex/'+str(nothing)+'/'
    html ='<a href="'+url+'">'+'Visit our HTML tutorial'+'</a>'
    return HttpResponse(html)


def cineple(request,cinemahall):
    url = '/cineplex/'+str(cinemahall)+'/'
    html ='<a href="'+url+'">'+'Visit our HTML tutorial'+'</a>'
    return HttpResponse(html)

def cineplexHome(request):
    #template = loader.get_template('cineplex/index.html')
    #'C:\Users\Foisol\Desktop\moviePlex\startbootstrap - heroic - features - gh - pages'
    context = { 'a':'b','c':'d' }
    return render(request,'cineplex/cineplexHome.html',context)


def showTime(request):
    #template = loader.get_template('cineplex/index.html')
    #'C:\Users\Foisol\Desktop\moviePlex\startbootstrap - heroic - features - gh - pages'
    context = { 'a':'b','c':'d' }
    return render(request,'cineplex/showTime.html',context)


def ticketPrice(request):
    #template = loader.get_template('cineplex/index.html')
    #'C:\Users\Foisol\Desktop\moviePlex\startbootstrap - heroic - features - gh - pages'
    context = { 'a':'b','c':'d' }
    return render(request,'cineplex/prices.html',context)