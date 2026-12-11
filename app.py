import requests

def get_weather(city):
    url = "https://wttr.in" + "/" + city + "?format=3"
    response = requests.get(url)
    if response.status_code == 200:
        return response.text
    return "Weather data nahi mil paya!"

if __name__ == "__main__":
    city_name = input("Shehar ka naam likhein (jaise Nirmal, Hyderabad): ")
    print(get_weather(city_name))
    
  
