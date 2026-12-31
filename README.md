MQTT payload formats:

json:
```text
weather_station/PWS-E4B08E {"indoor": {"temperature": 18.67, "humidity": 59, "barometric_pressure": 1024.38}, "outdoor": {"temperature": 9.17, "dew_point": 5.39, "humidity": 77, "wind_speed": 3.54, "wind_gust": 3.54, "wind_direction": 48, "rain_rate": 0.0, "daily_rain": 0.0, "solar_radiation": 0.0, "illuminance": 0.0, "uv_index": 0.0}, "channels": {"1": {"temperature": 9.0, "humidity": 75}}}
```

json_flat:
```text
weather_station/PWS-E4B08E {"indoor.temperature": 18.67, "indoor.humidity": 59, "indoor.barometric_pressure": 1024.38, "outdoor.temperature": 9.17, "outdoor.dew_point": 5.06, "outdoor.humidity": 76, "outdoor.wind_speed": 0.0, "outdoor.wind_gust": 0.0, "outdoor.wind_direction": 270, "outdoor.rain_rate": 0.0, "outdoor.daily_rain": 0.0, "outdoor.solar_radiation": 0.0, "outdoor.illuminance": 0.0, "outdoor.uv_index": 0.0, "channels.1.temperature": 9.0, "channels.1.humidity": 75}
```

individual:
```text
weather_station/PWS-E4B08E/indoor/temperature 18.67
weather_station/PWS-E4B08E/indoor/humidity 59
weather_station/PWS-E4B08E/indoor/barometric_pressure 1024.38
weather_station/PWS-E4B08E/outdoor/temperature 9.17
weather_station/PWS-E4B08E/outdoor/dew_point 5.06
weather_station/PWS-E4B08E/outdoor/humidity 76
weather_station/PWS-E4B08E/outdoor/wind_speed 2.74
weather_station/PWS-E4B08E/outdoor/wind_gust 2.74
weather_station/PWS-E4B08E/outdoor/wind_direction 48
weather_station/PWS-E4B08E/outdoor/rain_rate 0.0
weather_station/PWS-E4B08E/outdoor/daily_rain 0.0
weather_station/PWS-E4B08E/outdoor/solar_radiation 0.0
weather_station/PWS-E4B08E/outdoor/illuminance 0.0
weather_station/PWS-E4B08E/outdoor/uv_index 0.0
weather_station/PWS-E4B08E/channels/1/temperature 9.0
weather_station/PWS-E4B08E/channels/1/humidity 75
```

individual_flat:
```text
weather_station/PWS-E4B08E/indoor.temperature 18.67
weather_station/PWS-E4B08E/indoor.humidity 59
weather_station/PWS-E4B08E/indoor.barometric_pressure 1024.38
weather_station/PWS-E4B08E/outdoor.temperature 9.17
weather_station/PWS-E4B08E/outdoor.dew_point 5.06
weather_station/PWS-E4B08E/outdoor.humidity 76
weather_station/PWS-E4B08E/outdoor.wind_speed 3.22
weather_station/PWS-E4B08E/outdoor.wind_gust 3.22
weather_station/PWS-E4B08E/outdoor.wind_direction 186
weather_station/PWS-E4B08E/outdoor.rain_rate 0.0
weather_station/PWS-E4B08E/outdoor.daily_rain 0.0
weather_station/PWS-E4B08E/outdoor.solar_radiation 0.0
weather_station/PWS-E4B08E/outdoor.illuminance 0.0
weather_station/PWS-E4B08E/outdoor.uv_index 0.0
weather_station/PWS-E4B08E/channels.1.temperature 9.0
weather_station/PWS-E4B08E/channels.1.humidity 75
```