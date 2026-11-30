from django.http import JsonResponse, HttpResponse

def user_detail(request):
    data = {
        "id": 1,
        "name": "Devansh",
        "role": "Python Backend Developer",
        "is_active": True
    }

    return JsonResponse(data)

def home(request):
    return HttpResponse("Hello! Welcome to my first Django project.")