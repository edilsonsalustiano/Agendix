from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from . import models, forms


class BusineListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = models.Busine
    template_name = 'busine_list.html'
    context_object_name = 'business_list'
    permission_required = 'business.view_busine'

    def get_queryset(self):
        queryset = super().get_queryset()

        queryset = queryset.filter(owner=self.request.user)

        name = self.request.GET.get('name')

        if name:
            queryset = queryset.filter(name__icontains=name)

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['active_count'] = models.Busine.objects.filter(
            owner=self.request.user,
            is_active=True
        ).count()

        return context


class BusineCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = models.Busine
    template_name = 'busine_create.html'
    form_class = forms.BusineForm
    success_url = reverse_lazy('busine_list')
    permission_required = 'business.add_busine'

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


class BusineDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = models.Busine
    template_name = 'busine_detail.html'
    context_object_name = 'business'
    permission_required = 'business.view_busine'

    def get_queryset(self):
        return models.Busine.objects.filter(
            owner=self.request.user
        )


class BusineUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = models.Busine
    template_name = 'busine_update.html'
    form_class = forms.BusineForm
    success_url = reverse_lazy('busine_list')
    permission_required = 'business.change_busine'

    def get_queryset(self):
        return models.Busine.objects.filter(
            owner=self.request.user
        )


class BusineDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = models.Busine
    template_name = 'busine_delete.html'
    success_url = reverse_lazy('busine_list.html')
    permission_required = 'business.delete_busine'

    def get_queryset(self):
        return models.Busine.objects.filter(
            owner=self.request.user
        )