import requests
# from twilio.rest import Client
from requests.auth import HTTPBasicAuth
import os

MY_LAT = -33.701721
MY_LNG = 150.923935
MY_APPID = os.environ.get("MY_APPID")
user_id = os.environ.get("Mobile_MSG_UserID")
password = os.environ.get("Mobile_MSG_Password")

parameters = {
   "lat": MY_LAT,
   "lon": MY_LNG,
   "appid": MY_APPID,
   "cnt": 4,
    
}

response = requests.get(url = "https://api.openweathermap.org/data/2.5/forecast", params = parameters)
#response = requests.get("https://api.openweathermap.org/data/2.5/forecast?lat=-33.701721&lon=150.923935&appid=29b91d343991fd957e8090b4af5edea2")

response.raise_for_status()
#print(response.status_code)


will_rain = False
def umbrella_day_check():
   for day in range(parameters["cnt"]):
      # print(response.json()["list"][day]["dt_txt"])
      if response.json()["list"][day]["weather"][0]["id"] < 700:
         will_rain = True #if it rains at least once in the next 12 hours, then bring an umbrella. 
         #print("Take an umbrella")
      # else:
      #    print("Take a hat")
   if will_rain:
      data1 = {
    "enable_unicode": True,
    "messages": [
        {
            "to": "0433302972",
            "message": "It's going to rain tomorrow. Remember to bring an umbrella. I guess we are also going to have lunch at Parramatta Leagues Club ☔️ Go the Eels!!",
            "sender": "61485900177",
            "custom_ref": "tracking001"
        }
        
      ]
   }  
   response1 = requests.post('https://api.mobilemessage.com.au/v1/messages',
                         json=data1, auth=HTTPBasicAuth(user_id, password))
   print(response1.json())




#       client = Client(api_key, api_secret, account_sid) # print("Bring an umbrella")
#       message = client.messages.create(
#       body="It's going to rain today. Remember to bring an umbrella ☔️",
#       from_="+17372508034",
#       to="+61433302972",
# )
#       print(message.status)



umbrella_day_check()




# print(weather_data)


