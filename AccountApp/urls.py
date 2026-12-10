
from django.urls import path
from .views import *
from django.contrib.auth.views import (
LoginView, LogoutView)

urlpatterns = [
    path('home/<str:name>/', Home, name='home'),

    path('specialties/',
         ListSpecialtyView.as_view(),
         name='listSpecialties'),

    path('specialties/<int:id>/',
         DetailsSpecialty,
         name='detailsSpecialty'),

    path('specialties/create/',
         AddSpecialtyView.as_view(),
         name='createSpecialty'),


     
    path('specialties/<int:pk>/update/',
         UpdateSpecialtyView.as_view(),
         name='updateSpecialty'),

     path('specialities/<int:pk>/delete/',
          DeleteSpecialityView.as_view(),
          name='deleteSpeciality'),

     path('login/', LoginView.as_view(
          template_name='accounts/login_form.html'),
          name='login'),
          
     path('logout/', LogoutView.as_view(),
           name='logout'),
]


