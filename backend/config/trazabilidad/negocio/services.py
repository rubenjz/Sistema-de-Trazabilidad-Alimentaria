from trazabilidad.datos.repository import (
    LoteRepository,
    TransformacionRepository,
    LogisticaRepository
)

class TrazabilidadService:

    @staticmethod
    def registrar_lote(data):
        # Aquí podrías validar reglas
        return LoteRepository.crear_lote(data)

    @staticmethod
    def registrar_transformacion(data):
        return TransformacionRepository.crear_transformacion(data)

    @staticmethod
    def registrar_logistica(data):
        # Ejemplo de regla de negocio
        if data["temperatura"] > 10:
            raise ValueError("Temperatura fuera de rango")
        return LogisticaRepository.crear_logistica(data)
