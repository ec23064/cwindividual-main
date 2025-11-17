import json
from django.http import JsonResponse, HttpResponseBadRequest, HttpResponseNotAllowed
from django.views.decorators.csrf import csrf_exempt
from .models import Journey, Destination

@csrf_exempt
def journey_api(request, pk=None):
    """
    Handles GET, POST, PUT, DELETE HTTP methods for Journey model.
    """
    if request.method == 'GET':
        if pk:
            try:
                j = Journey.objects.get(pk=pk)
                data = {
                    'id': j.id,
                    'name': j.name,
                    'description': j.description,
                    'is_confirmed': j.is_confirmed,
                    'budget': j.budget,
                    'start_date': j.start_date.isoformat() if j.start_date else None,
                }
                return JsonResponse(data)
            except Journey.DoesNotExist:
                return JsonResponse({'error': 'Journey not found'}, status=404)
        else:
            journeys = Journey.objects.all()
            data = [{
                'id': j.id,
                'name': j.name,
                'description': j.description,
                'is_confirmed': j.is_confirmed,
                'budget': j.budget,
                'start_date': j.start_date.isoformat() if j.start_date else None,
            } for j in journeys]
            return JsonResponse(data, safe=False)

    elif request.method == 'POST':
        try:
            body = json.loads(request.body)
            j = Journey.objects.create(
                name=body.get('name', ''),
                description=body.get('description', ''),
                is_confirmed=body.get('is_confirmed', False),
                budget=body.get('budget', 0),
                start_date=body.get('start_date'),
            )
            return JsonResponse({'id': j.id}, status=201)
        except Exception as e:
            return HttpResponseBadRequest(str(e))

    elif request.method == 'PUT':
        if not pk:
            return HttpResponseBadRequest('Missing Journey ID for update.')
        try:
            j = Journey.objects.get(pk=pk)
            body = json.loads(request.body)
            j.name = body.get('name', j.name)
            j.description = body.get('description', j.description)
            j.is_confirmed = body.get('is_confirmed', j.is_confirmed)
            j.budget = body.get('budget', j.budget)
            j.start_date = body.get('start_date', j.start_date)
            j.save()
            return JsonResponse({'message': 'Journey updated'})
        except Journey.DoesNotExist:
            return JsonResponse({'error': 'Journey not found'}, status=404)

    elif request.method == 'DELETE':
        if not pk:
            return HttpResponseBadRequest('Missing Journey ID for delete.')
        try:
            j = Journey.objects.get(pk=pk)
            j.delete()
            return JsonResponse({'message': 'Journey deleted'})
        except Journey.DoesNotExist:
            return JsonResponse({'error': 'Journey not found'}, status=404)

    else:
        return HttpResponseNotAllowed(['GET', 'POST', 'PUT', 'DELETE'])


@csrf_exempt
def destination_api(request, pk=None):
    """
    Handles GET, POST, PUT, DELETE HTTP methods for Destination model.
    """
    if request.method == 'GET':
        if pk:
            try:
                d = Destination.objects.get(pk=pk)
                data = {
                    'id': d.id,
                    'place': d.place,
                    'details': d.details,
                    'is_visited': d.is_visited,
                    'length_of_stay': d.length_of_stay,
                    'arrival_date': d.arrival_date.isoformat() if d.arrival_date else None,
                    'journey': d.journey.id if d.journey else None,
                }
                return JsonResponse(data)
            except Destination.DoesNotExist:
                return JsonResponse({'error': 'Destination not found'}, status=404)
        else:
            destinations = Destination.objects.all()
            data = [{
                'id': d.id,
                'place': d.place,
                'details': d.details,
                'is_visited': d.is_visited,
                'length_of_stay': d.length_of_stay,
                'arrival_date': d.arrival_date.isoformat() if d.arrival_date else None,
                'journey': d.journey.id if d.journey else None,
            } for d in destinations]
            return JsonResponse(data, safe=False)

    elif request.method == 'POST':
        try:
            body = json.loads(request.body)
            journey_id = body.get('journey')
            if journey_id is None:
                return HttpResponseBadRequest('Missing journey ID')
            d = Destination.objects.create(
                place=body.get('place', ''),
                details=body.get('details', ''),
                is_visited=body.get('is_visited', False),
                length_of_stay=body.get('length_of_stay', 0),
                arrival_date=body.get('arrival_date'),
                journey_id=journey_id,
            )
            return JsonResponse({'id': d.id}, status=201)
        except Exception as e:
            return HttpResponseBadRequest(str(e))

    elif request.method == 'PUT':
        if not pk:
            return HttpResponseBadRequest('Missing Destination ID for update.')
        try:
            d = Destination.objects.get(pk=pk)
            body = json.loads(request.body)
            d.place = body.get('place', d.place)
            d.details = body.get('details', d.details)
            d.is_visited = body.get('is_visited', d.is_visited)
            d.length_of_stay = body.get('length_of_stay', d.length_of_stay)
            d.arrival_date = body.get('arrival_date', d.arrival_date)
            journey_id = body.get('journey')
            if journey_id is not None:
                d.journey_id = journey_id
            d.save()
            return JsonResponse({'message': 'Destination updated'})
        except Destination.DoesNotExist:
            return JsonResponse({'error': 'Destination not found'}, status=404)

    elif request.method == 'DELETE':
        if not pk:
            return HttpResponseBadRequest('Missing Destination ID for delete.')
        try:
            d = Destination.objects.get(pk=pk)
            d.delete()
            return JsonResponse({'message': 'Destination deleted'})
        except Destination.DoesNotExist:
            return JsonResponse({'error': 'Destination not found'}, status=404)

    else:
        return HttpResponseNotAllowed(['GET', 'POST', 'PUT', 'DELETE'])
