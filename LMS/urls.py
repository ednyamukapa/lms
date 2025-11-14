
from django.contrib import admin
from django.urls import path, include
from .import views, user_login
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    path('base', views.BASE, name='base'),

    path('', views.HOME, name='home'),

##    path('courses', views.ALL_COURSES, name='all-courses'),

    path('course', views.SINGLE_COURSE, name='single-course'),

    path('contact', views.CONTACT_US, name='contact-us'),

    path('about', views.ABOUT_US, name='about-us'),

    path('accounts/register', user_login.REGISTER, name='register'),

    path('accounts/', include('django.contrib.auth.urls')),

    path('dologin', user_login.DO_LOGIN, name='dologin'),

    path('accounts/password-reset', views.PASSWORD_RESET, name='password-reset'),

    path('accounts/password-reset-complete', views.PASSWORD_RESET_COMPLETE, name='password-reset-complete'),

    path('accounts/profile', user_login.PROFILE, name='profile'),

    path('accounts/profile/update', user_login.PROFILE_UPDATE, name='profile-update'),


]+ static(settings.MEDIA_URL, document_root = settings.MEDIA_ROOT)
