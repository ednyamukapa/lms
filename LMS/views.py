from django.shortcuts import redirect, render
from app.models import Categories, Course

def BASE(request):
    return render(request, 'base.html')

def HOME(request):
    category = Categories.objects.all().order_by('id')[0:5]
    course = Course.objects.filter(status = 'PUBLISH').order_by('id')

    context = {
        'category':category,
        'course':course,
    }
    return render(request, 'Main/home.html')

def SINGLE_COURSE(request):
    category = Categories.get_all_categories(Categories)
    context = {
        'category':category,
    }
    return render(request, 'Main/single-course.html')

def CONTACT_US(request):
    return render(request, 'Main/contact-us.html')

def ABOUT_US(request):
    return render(request, 'Main/about-us.html')

def DO_LOGIN(request):
    return render(request)

def PASSWORD_RESET(request):
    return render(request, 'registration/password-reset.html')

def PASSWORD_RESET_COMPLETE(request):
    return render(request, 'registration/password-reset-complete.html')

