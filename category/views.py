from django.urls import reverse_lazy
from . import models, forms
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.views.generic import ListView, CreateView, UpdateView, DetailView, DeleteView


class CategoryListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = models.Category
    template_name = 'category_list.html'
    context_object_name = 'categories_list'
    permission_required = 'category.view_category'

    def get_queryset(self):
        queryset = super().get_queryset()

        queryset = queryset.filter(
            business__owner=self.request.user)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['active_count'] = self.get_queryset().filter(
            is_active=True
        ).count()

        return context


class CategoryCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = models.Category
    template_name = 'category_create.html'
    form_class = forms.CategoryForm
    success_url = 'category_list.html'
    permission_required = 'category.view_category'

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


class CategoryDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = models.Category
    template_name = 'category_detail.html'
    context_object_name = 'categories'
    permission_required = 'category.view_category'

    def get_queryset(self):
        return models.Category.objects.filter(
            business__owner=self.request.user
        )


class CategoryUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = models.Category
    template_name = 'category_update.html'
    permission_required = 'category.view_category'

    def get_queryset(self):
        return models.Category.objects.filter(
            business__owner=self.request.user
        )


class CategoryDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = models.Category
    template_name = 'category_delete.html'
    success_url = reverse_lazy('category_list.html')
    permission_required = 'category.delete_category'
