from django.http import JsonResponse

def user_list(request):
    users = [
        {"id": 1, "name": "Kishore"},
        {"id": 2, "name": "Ajay"},
        {"id": 3, "name": "Rahul"},
    ]
    return JsonResponse(users, safe=False)
