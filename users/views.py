from django.shortcuts import render,redirect
from .models import *
from .forms import *



def my_profile_view(request):

    profile = Profile.objects.all()
    p_form = ProfileForm(instance=request.user.profile)

    if request.method=='POST':
        p_form = ProfileForm(request.POST,request.FILES,instance=request.user.profile)

        if p_form.is_valid():
            p_form.save()
            return redirect('profile')

    return render(request,'users/profile.html',{'profile':profile,'p_form':p_form})