from django.http import HttpResponse

def home(request):
    return HttpResponse("Hello Ena panriga Saptigala...")

def student(request):
    return HttpResponse("Ena panriga")

def master(request):
    return HttpResponse("Vanga Pazhagalam...")

