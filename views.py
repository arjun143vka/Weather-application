import requests
from django.shortcuts import render
from .form import CityForm

def get_weather(request):
    weather_data=None
    error=None
    form=None

    if request.method=='POST':
        form=CityForm(request.POST)
        if form.is_valid():
            city=form.cleaned_data['city']
            api_key='75b15c4e4df87349f01995ed07770fae'
            url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric'
            response=requests.get(url)
            if response.status_code==200:
                data=response.json()
                weather_data={
                    'city':city,
                    'temperature':data['main']['temp'],
                    'description':data['weather'][0]['description'],
                    'humidity':data['main']['humidity'],
                    'icon':data['weather'][0]['icon']
                }
            else:
                error='City Not found'
        else:
            form=CityForm()
    return render(request, 'index.html',{'form':form,'weather_data':weather_data,'error':error})
