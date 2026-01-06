from django.urls import path
from .presentacion.views import (
    crear_lote,
    crear_transformacion,
    crear_logistica
)

urlpatterns = [
    path("lotes/", crear_lote),
    path("transformaciones/", crear_transformacion),
    path("logistica/", crear_logistica),
]
