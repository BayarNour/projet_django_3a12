from django.http import HttpResponse
from django.shortcuts import render
from django.views.generic import DeleteView, ListView, CreateView, UpdateView
from AccountApp.models import Speciality
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
def Home(request, name):
    return HttpResponse(f'Hello, {name}!')


def ListSpecialties(LoginRequiredMixin,request):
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



class UpdateSpecialtyView(UpdateView):
    model = Speciality
    template_name = 'accounts/form.html'
    fields = ['name']
    success_url = reverse_lazy('listSpecialties')

class DeleteSpecialityView(DeleteView):
    model = Speciality
    template_name = 'accounts/confirm_delete.html'
    success_url = reverse_lazy('listSpecialties')