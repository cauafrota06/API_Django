from django.contrib import admin
from .models import Client, Product, Employee, Sale

# Registrando os modelos para aparecerem no painel
admin.site.register(Client)
admin.site.register(Product)
admin.site.register(Employee)
admin.site.register(Sale)