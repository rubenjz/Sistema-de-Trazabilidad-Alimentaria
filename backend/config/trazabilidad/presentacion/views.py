import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from trazabilidad.negocio.services import TrazabilidadService


def cors_response(response):
    response["Access-Control-Allow-Origin"] = "*"
    response["Access-Control-Allow-Methods"] = "POST, OPTIONS"
    response["Access-Control-Allow-Headers"] = "Content-Type"
    return response


@csrf_exempt
def crear_lote(request):

    if request.method == "OPTIONS":
        return cors_response(JsonResponse({}, status=200))

    if request.method == "POST":
        try:
            data = json.loads(request.body)
            lote = TrazabilidadService.registrar_lote(data)

            return cors_response(JsonResponse({
                "id": lote.id,
                "producto": lote.producto,
                "origen": lote.origen,
                "fecha_cosecha": str(lote.fecha_cosecha)
            }, status=201))

        except Exception as e:
            return cors_response(JsonResponse({"error": str(e)}, status=400))

    return cors_response(JsonResponse({"error": "Método no permitido"}, status=405))


@csrf_exempt
def crear_transformacion(request):

    if request.method == "OPTIONS":
        return cors_response(JsonResponse({}, status=200))

    if request.method == "POST":
        try:
            data = json.loads(request.body)
            t = TrazabilidadService.registrar_transformacion(data)

            return cors_response(JsonResponse({
                "id": t.id,
                "tipo": t.tipo,
                "fecha": str(t.fecha)
            }, status=201))

        except Exception as e:
            return cors_response(JsonResponse({"error": str(e)}, status=400))

    return cors_response(JsonResponse({"error": "Método no permitido"}, status=405))


@csrf_exempt
def crear_logistica(request):

    if request.method == "OPTIONS":
        return cors_response(JsonResponse({}, status=200))

    if request.method == "POST":
        try:
            data = json.loads(request.body)
            l = TrazabilidadService.registrar_logistica(data)

            return cors_response(JsonResponse({
                "id": l.id,
                "temperatura": str(l.temperatura),
                "fecha_entrega": str(l.fecha_entrega)
            }, status=201))

        except Exception as e:
            return cors_response(JsonResponse({"error": str(e)}, status=400))

    return cors_response(JsonResponse({"error": "Método no permitido"}, status=405))
