from django.contrib import admin
from .models import Sala, Reserva

class SalaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'capacidad', 'habilitada') 
    list_filter = ('habilitada',) 

admin.site.register(Sala, SalaAdmin) 
admin.site.register(Reserva)