from django.http import HttpResponse

def data_page(request):
    return HttpResponse("<h1>Это страница Data</h1>")

def test_page(request):
    return HttpResponse("<h1>Это страница Test</h1>")
