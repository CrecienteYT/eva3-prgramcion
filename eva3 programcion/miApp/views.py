from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.contrib.auth.decorators import login_required
from datetime import timedelta
from .models import Sala, Reserva
from .forms import ReservaForm

def home(request):
    salas = Sala.objects.all()
    ahora = timezone.now()

    for sala in salas:
        sala.ocupada = sala.reservas.filter(inicio__lte=ahora, termino__gt=ahora).exists()

    return render(request, "home.html", {"salas": salas})

@login_required
def reservar(request, sala_id):
    sala = get_object_or_404(Sala, id=sala_id)

    if not sala.habilitada:
        return render(request, "error.html", {"mensaje": "La sala está deshabilitada."})

    ahora = timezone.now()
    if sala.reservas.filter(inicio__lte=ahora, termino__gt=ahora).exists():
        return render(request, "error.html", {"mensaje": "La sala está ocupada actualmente."})

    if request.method == 'POST':
        form = ReservaForm(request.POST) 
        if form.is_valid():
            reserva = form.save(commit=False) 
            
        
            reserva.sala = sala
            reserva.usuario = request.user 
            reserva.inicio = ahora
            reserva.termino = ahora + timedelta(hours=2) 
            
          
            reserva.save() 
            return redirect("home")
    else:
        
        form = ReservaForm() 
    
    # Renderiza la plantilla con el formulario
    return render(request, "reservar.html", {"sala": sala, "form": form})
def detalle_sala(request, sala_id):
    sala = get_object_or_404(Sala, id=sala_id)
    
    reserva_activa = None
    ahora = timezone.now()
    
    try:
        reserva_activa = sala.reservas.get(inicio__lte=ahora, termino__gt=ahora)
    except Reserva.DoesNotExist:
        pass 
        
    contexto = {
        'sala': sala,
        'reserva': reserva_activa 
    }
    
    return render(request, 'detalle_sala.html', contexto)
