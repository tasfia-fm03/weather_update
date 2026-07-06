import requests

API_key="393233ca95b81ce06cd51c2284b6dd11"

#city= input("Enter a city name : ")

#test_url= https://api.openweathermap.org/data/2.5/weather?q=dhaka&appid=393233ca95b81ce06cd51c2284b6dd11&units=metric

Base_url= "https://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    url= f'{Base_url}?q={city}&appid={API_key}&units=metric'

    response = requests.get(url)
    #print(response.status_code)

    if response.status_code== 200:
        data= response.json()
        #print(data)
        weather = data['weather'][0]['description']
        #print(weather)
        
        
        temp= data['main']['temp']
        feel_temp= data['main']['feels_like']
        pressure=data['main']['pressure']
        humidity= data['main']['humidity']
        visibility= data['visibility']
        wind= data['wind']['speed']
        print(f"city:{data['name']}")
        print(f"Weather: {weather}")
        print(f"Temparature:{temp}°C")
        print(f"Feel like :{feel_temp}°C")
        print(f"Pressure:{ pressure}hpa")
        print(f"humidity:{ humidity}%")
        print(f"visibility: {visibility}meters")
        print(f"Wind: {wind}m/s")
        
    else:
        print("City not found. Please enter the correct city name ")

while True:       
    user_input= input("Enter a city name or type 'exit' to quite: ")
    if user_input.lower()=='exit':
        break
    print('--'*40)
    get_weather(user_input)
    print('--'*40)