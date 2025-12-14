from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from datetime import datetime


def home(request):
    html = """
    <ul style="font-size: 1.3em; line-height: 2em;">
        <li><a href="/hello/Анна/2002/">Параметри в URL (hello/Ім'я/Рік)</a></li>
        <li><a href="/hello2/?name=Петро&year=1998">GET-параметри</a></li>
        <li><a href="/hello2/">Без параметрів (дефолтні значення)</a></li>
        
    """
    return HttpResponse(html)


def hello_path(request, name, year):
    age = datetime.now().year - year
    return HttpResponse(f"Hello {name}! Тобі {age} років.")

def hello_get(request):
    name = request.GET.get('name', 'Гість')
    try:
        year = int(request.GET.get('year', 2000))
    except (TypeError, ValueError):
        year = 2000
    age = datetime.now().year - year
    return HttpResponse(f"Hello {name}! Тобі {age} років.")

@csrf_exempt
def hello_post(request):
    if request.method != "POST":
        return HttpResponse("Потрібен POST-запит", status=405)

    name = request.POST.get('name', 'Гість')
    try:
        year = int(request.POST.get('year', 2000))
    except (TypeError, ValueError):
        year = 2000
    age = datetime.now().year - year
    return HttpResponse(f"Hello {name}! Тобі {age} років.")

@csrf_exempt
def compress_view(request):
    if request.method != "POST":
        return HttpResponse("Тільки POST", status=405)

    text = request.POST.get('data', '') or request.body.decode('utf-8', errors='ignore').strip()

    if not text:
        return HttpResponse("Надішли дані в параметрі data")

    result = []
    count = 1
    for i in range(1, len(text)):
        if text[i] == text[i-1]:
            count += 1
        else:
            result.append(text[i-1] + str(count))
            count = 1
    result.append(text[-1] + str(count))

    return HttpResponse(f"Стиснуто: {''.join(result)}")


@csrf_exempt
def decompress_view(request):
    if request.method != "POST":
        return HttpResponse("Тільки POST", status=405)

    data = request.POST.get('compressed', '') or request.body.decode('utf-8', errors='ignore').strip()

    if not data:
        return HttpResponse("Надішли стиснені дані в параметрі compressed")

    result = []
    i = 0
    while i < len(data):
        char = data[i]
        i += 1
        num = ''
        while i < len(data) and data[i].isdigit():
            num += data[i]
            i += 1
        count = int(num) if num else 1
        result.append(char * count)

    return HttpResponse(f"Розпаковано: {''.join(result)}")