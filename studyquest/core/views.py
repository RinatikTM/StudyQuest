import json
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from .models import PlayerState


def index(request):
    if not request.session.session_key:
        request.session.create()
    return render(request, 'core/index.html')


@csrf_exempt
@require_http_methods(["POST"])
def save_state(request):
    try:
        data = json.loads(request.body)
        session_key = request.session.session_key

        if not session_key:
            request.session.create()
            session_key = request.session.session_key

        player, _ = PlayerState.objects.get_or_create(session_key=session_key)
        player.username = data.get('username', 'Scholar')
        player.xp = data.get('xp', 0)
        player.level = data.get('level', 1)
        player.streak = data.get('streak', 0)
        player.tasks_completed = data.get('tasksCompleted', 0)
        player.set_state(data)
        player.save()

        return JsonResponse({'status': 'ok'})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@require_http_methods(["GET"])
def load_state(request):
    try:
        session_key = request.session.session_key
        if not session_key:
            return JsonResponse({'state': None})

        player = PlayerState.objects.filter(session_key=session_key).first()
        if player:
            return JsonResponse({'state': player.get_state()})
        return JsonResponse({'state': None})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)
