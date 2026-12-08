import requests
import os
from twilio.rest import Client


api_key = os.environ["OWM_API_KEY"]
account_sid = os.environ["TWILIO_ACCOUNT_SID"]
auth_token = os.environ["TWILIO_AUTH_TOKEN"]
from_number = os.environ["TWILIO_FROM_NUMBER"]
to_number = os.environ["MY_PHONE_NUMBER"]

end_point = "https://api.openweathermap.org/data/2.5/forecast"

weather_params = {
    "lon": 35.928371,
    "lat": 31.945368,
    "appid": api_key,
    "cnt": 4,
}

response = requests.get(end_point, params=weather_params)
response.raise_for_status()
weather_data = response.json()

umbrella = False
for hour_data in weather_data["list"]:
    condition_code = hour_data["weather"][0]["id"]
    if condition_code < 700:
        umbrella = True

if umbrella:
    print("Bring An Umbrella!")

    client = Client(account_sid, auth_token)
    message = client.messages.create(
        body="sms_event_notifications",
        from_=from_number,
        to=to_number,
    )
    print(message.status)
