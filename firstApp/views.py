from django.shortcuts import render
from .models import Data
from django.utils import timezone
from time import sleep
import requests

def index(request):
    current_data = Data.objects.all()
    context = {
        "var1": [1, 2, 3],
        "var2": 'HTML',
    }

    return render(request, "firstApp/index.html", context)

def DBout(request):
    for i in range(10):
        x = Data(data_text="",
                 pub_date=timezone.now().strftime("%Y-%m-%d %H:%M:%S"))
        x.data_text = "some text at "
        x.save()
        sleep(0.1)
    current_data = Data.objects.all()
    context = {
        "var1": current_data,
    }
    return render(request, "firstApp/DBout.html", context)

def TFL(request):
    response = requests.get('https://api.tfl.gov.uk/line/bakerloo/arrivals')
    data = response.json()
    output = []
    for element in data:
        if element['stationName'] == 'Kilburn Park Underground Station':
            try:
                output.append('Direction: towards '+ element['destinationName']+'. '+str(element['timeToStation'])+' seconds till arrival')
            except:
                pass
    context = {
        "var1": output,
    }
    return render(request, "firstApp/TFLpage.html", context)