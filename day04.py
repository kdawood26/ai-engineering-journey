# import requests
# url="https://api.open-meteo.com/v1/forecast?latitude=13.08&longitude=80.27&current_weather=true"
# response=requests.get(url)
# print(response.status_code)
# data=response.json()
# print(data["current_weather"]["temperature"])

# import requests
# url = "https://api.open-meteo.com/v1/forecast?latitude=12.97&longitude=77.59&current_weather=true"
# response=requests.get(url)
# print(response.status_code)
# data=response.json()
# print(data["current_weather"]["temperature"])
# print(data["current_weather"]["windspeed"])

# burl="https://api.open-meteo.com/v1/forecast?latitude=13.038&longitude=80.27&hourly=temperature_2m,weather_code,wind_speed_10m&current_weather=true"
# # params={
# #     "latitude":12.97,
# #     "longitude":77.59,
# #     "current_weather": True
# # }
# response=requests.get(burl)
# new_data=response.json()
# print(new_data["current_weather"]["temperature"])
# print(new_data["current_weather"]["windspeed"])


import requests
url = "https://api.open-meteo.com/v1/forecast?latitude=12.97&longitude=77.59&current_weather=true"
response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    print("Temperature:", data["current_weather"]["temperature"])
else:
    print("API failed with status:", response.status_code)
    