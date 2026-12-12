from django.shortcuts import render, redirect
from .models import *


def menu(request):
    menu = MenuItem.objects.all()
    return render(request, 'menu.html', {'menu': menu})


def addmenu(request):
    if request.method == "POST":

        MenuItem.objects.create(
            name=request.POST['name'],
            price=request.POST['price'],
            category=request.POST['category'],
            available=request.POST['available'],
            restaurant_id=request.POST['restaurant']
        )

        msg = "Menu Added Successfully!"
        restaurant = Restaurant.objects.all()
        return render(request, 'addmenu.html', {'msg': msg,'restaurant': restaurant})

    restaurant = Restaurant.objects.all()
    return render(request, 'addmenu.html', {'restaurant': restaurant})


def editmenu(request, pk):
    menu = MenuItem.objects.get(pk=pk)
    restaurant = Restaurant.objects.all()
    if request.method == "POST":
        menu.name = request.POST['name']
        menu.price = request.POST['price']
        menu.category = request.POST['category']
        menu.available = request.POST.get('available') == 'on'
        menu.restaurant_id = request.POST['restaurant']
        menu.save()
        return redirect('menu')

    return render(request, 'editmenu.html', {'menu': menu,'restaurant': restaurant})


def deletemenu(request, pk):
    menu = MenuItem.objects.get(pk=pk)

    if request.method == "POST":
        menu.delete()
        return redirect('menu')

    return render(request, 'deletemenu.html', {'menu': menu})