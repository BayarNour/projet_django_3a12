from django.http import HttpResponse
from django.shortcuts import render
from django.views.generic import ListView, CreateView
from AccountApp.models import Speciality
from django.urls import reverse_lazy
def Home(request, name):
    return HttpResponse(f'Hello, {name}!')

def ListSpecialties(request):
    specialties = Speciality.objects.all()
    return render(
        request,
        'accounts/list_specialty.html',
        {'specialties': specialties}
    )
def DetailsSpecialty(request, id):

    specialty = Speciality.objects.get(pk=id)

    return render(request,
    'accounts/details_specialty.html',
    {'specialty': specialty})


class ListSpecialtyView(ListView):
    model = Speciality
    template_name = 'accounts/list_specialty.html'
    context_object_name = 'specialties'

class AddSpecialtyView(CreateView):
    model = Speciality
    template_name = 'accounts/form.html'
    fields = ['name']
    success_url = reverse_lazy('listSpecialties')