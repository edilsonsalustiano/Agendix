from django import forms
from . import models


class BusineForm(forms.ModelForm):

    class Meta:
        model = models.Busine
        fields = ['name', 'cnpj', 'phone', 'email', 'address']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nome da empresa'
            }),

            'cnpj': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '00.000.000/0000-00'
            }),

            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '(00) 00000-0000'
            }),

            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'E-mail empresarial'
            }),

            'address': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Endereço da empresa',
                'rows': 3
            }),
        }

        labels = {
            'name': 'Nome',
            'cnpj': 'Cnpj',
            'phone': 'Telefone',
            'email': 'Email',
            'address': 'Endereço',
        }