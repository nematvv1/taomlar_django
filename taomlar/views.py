from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Taom

class TaomListView(ListView):
    model = Taom
    template_name = 'taomlar/taom_list.html'
    context_object_name = 'taomlar'

class TaomDetailView(DetailView):
    model = Taom
    template_name = 'taomlar/taom_detail.html'

class TaomCreateView(CreateView):
    model = Taom
    fields = ['name', 'price', 'description']
    template_name = 'taomlar/taom_form.html'
    success_url = reverse_lazy('taom_list')

class TaomUpdateView(UpdateView):
    model = Taom
    fields = ['name', 'price', 'description']
    template_name = 'taomlar/taom_form.html'
    success_url = reverse_lazy('taom_list')

class TaomDeleteView(DeleteView):
    model = Taom
    template_name = 'taomlar/taom_confirm_delete.html'
    success_url = reverse_lazy('taom_list')
