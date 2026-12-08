# Rain Alert ☔

A small Python script that checks the weather forecast for the next 12 hours and sends me an SMS if it is going to rain, so I remember to bring an umbrella.

## How it works

1. Calls the [OpenWeatherMap 5-day forecast API](https://openweathermap.org/forecast5) for my location and takes the next 4 forecast slots (3 hours each = 12 hours).
2. Checks the weather condition code of each slot. Any code below `700` means rain, drizzle, snow or a thunderstorm.
3. If any slot has one of those codes, it prints `Bring An Umbrella!` and sends an SMS through [Twilio](https://www.twilio.com/).

## About the SMS text

The SMS is **supposed to say "Bring an umbrella"**. But I am on a Twilio **trial account**, and trial accounts do not allow custom message text. They only accept the name of one of Twilio's predefined templates as the message body, otherwise the API returns:

```
Invalid template name. Trial accounts can only use predefined SMS templates.
```

So the script sends the `sms_event_notifications` template instead. The SMS still arrives when it is going to rain, it just carries Twilio's template text instead of mine. On a paid (upgraded) Twilio account, replace the body with your own text:

```python
body="It's going to rain today. Bring an umbrella ☔"
```

See [Twilio's trial SMS docs](https://www.twilio.com/docs/usage/trials/try-out-sms) for the list of allowed templates.

## Setup

Requires [uv](https://docs.astral.sh/uv/).

```bash
uv sync
```

Create a `.env` file in the project folder (it is git-ignored, never commit it):

```
OWM_API_KEY=your_openweathermap_api_key
TWILIO_ACCOUNT_SID=your_twilio_account_sid
TWILIO_AUTH_TOKEN=your_twilio_auth_token
TWILIO_FROM_NUMBER=+1xxxxxxxxxx
MY_PHONE_NUMBER=+962xxxxxxxxx
```

On a Twilio trial account, `MY_PHONE_NUMBER` must be a verified caller ID.

## Run

```bash
uv run --env-file .env main.py
```

To change the location, edit `lat` and `lon` in `main.py`.
