from .models import Lote, Transformacion, Logistica

class LoteRepository:

    @staticmethod
    def crear_lote(data):
        return Lote.objects.create(**data)

    @staticmethod
    def obtener_todos():
        return Lote.objects.all()


class TransformacionRepository:

    @staticmethod
    def crear_transformacion(data):
        return Transformacion.objects.create(**data)


class LogisticaRepository:

    @staticmethod
    def crear_logistica(data):
        return Logistica.objects.create(**data)
