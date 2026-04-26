from django.shortcuts import render


def about_us(request):
    return render(request,'creators/about.html')