from django.shortcuts import render
from django.http import JsonResponse

distance = 500
running = False
selected_bus = ""

def home(request):
    return render(request, "home.html")

def select_bus(request):
    return render(request, "select.html")

def tracking(request):
    return render(request, "tracking.html")

def command(request):
    global distance, running, selected_bus

    text = request.GET.get("text", "").lower()
    response = ""

    if "bus" in text:
        selected_bus = text
        response = f"{selected_bus} selected"

    elif "start" in text:
        running = True
        distance = 500
        response = "Navigation started"

    elif "stop" in text:
        running = False
        response = "Navigation stopped"

    elif "status" in text:
        response = f"Bus is {distance} meters away"

    if running:
        distance -= 25
        if distance <= 100:
            response = "Alert! Bus is nearby"

    return JsonResponse({
        "message": response,
        "distance": distance
    })
