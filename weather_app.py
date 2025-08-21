import requests



#the open meteo needs coordinates, so here we use geocoding api to transform a city name to coordinates
def city_inp():
    while True:
        city = input("Type the city you want to see the weather forecast of: ")
        url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}"
        city_request = requests.get(url)
        city_json = city_request.json()
        results = city_json.get("results")
        if not results:
            print("Type a valid city in the following form: 'City','Country'")
            continue
        else:
            latitude = results[0].get("latitude")
            longitude = results[0].get("longitude")
            elevation = results[0].get("elevation")

        coordinates_lst = [latitude, longitude, elevation]
        return coordinates_lst


#Here we get the number of days that the user want to get the weather forecast of
def days_inp():
    while True:
        inp = input("How many days would you like to get a forecast for the specified city?(MAX 5 days!): ")
        try:
            int_inp = int(inp)
        except:
            print("Type a valid integer")
            continue
        if int_inp >= 1 and int_inp <= 5:
            return int_inp
        else:
            print("Type a number bigger than 0 and less or equal to 5!")
            continue


#Here we put our coordinates and the weather info parameters so we can get our wanted results
def get_weather(coordinates_lst, prediction_days):
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": coordinates_lst[0],
        "longitude": coordinates_lst[1],
        "forecast_days": prediction_days,
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_probability_max,weather_code,wind_direction_10m_dominant,wind_speed_10m_max",
        "timezone": "auto"
        }
    r = requests.get(url, params=params)
    return r


#here we decrypt the weather code so we can print the main weather type of the day
def wmo_decrypt(code_lst):
    wmo_lst = []
    for code in code_lst:
        if int(code) == 0:
            wmo_lst.append("Clear Sky")
        elif int(code) == 1:
            wmo_lst.append("Mainly Clear Sky")
        elif int(code) == 2:
            wmo_lst.append("Partly Cloudy")
        elif int(code) == 3:
            wmo_lst.append("Cloudy")
        elif int(code) == 45 or code == 48:
            wmo_lst.append("Foggy")
        elif int(code) == 51:
            wmo_lst.append("Light Drizzle")
        elif int(code) == 53:
            wmo_lst.append("Moderate Drizzle")
        elif int(code) == 55:
            wmo_lst.append("Heavy Drizzle")
        elif int(code) == 56:
            wmo_lst.append("Light Freezing Drizzle")
        elif int(code) == 57:
            wmo_lst.append("Dense Freezing Drizzle")
        elif int(code) == 61 or code == 80:
            wmo_lst.append("Light Rain")
        elif int(code) == 63 or code == 81:
            wmo_lst.append("Moderate Rain")
        elif int(code) == 65 or code == 82:
            wmo_lst.append("Heavy Rain")
        elif int(code) == 66:
            wmo_lst.append("Light Freezing Rain")
        elif int(code) == 67:
            wmo_lst.append("Heavy Freezing Rain")
        elif int(code) == 71:
            wmo_lst.append("Light Snowfall")
        elif int(code) == 73 or code == 85:
            wmo_lst.append("Moderate Snowfall")
        elif int(code) == 75 or code == 86:
            wmo_lst.append("Heavy Snowfall")
        elif int(code) == 77:
            wmo_lst.append("Snow Grains")
        elif int(code) == 95:
            wmo_lst.append("Thunderstorm")
        elif int(code) == 96 or code == 99:
            wmo_lst.append("Thunderstorm With Hail")
        
    return wmo_lst


#Here we get the result in degrees from open meteo api and we convert it to word directions for people to understand easier!
def direction_convertion(wind_direction_lst):
    dir_lst = []
    for dir in wind_direction_lst:
        if int(dir) >= 345 or int(dir) <= 15:
            dir_lst.append("N")
        elif int(dir) > 15 and int(dir) < 75:
            dir_lst.append("NE")
        elif int(dir) >= 75 and int(dir) <= 105:
            dir_lst.append("E")
        elif int(dir) > 105 and int(dir) < 165:
            dir_lst.append("SE")
        elif int(dir) >= 165 and int(dir) <= 195:
            dir_lst.append("S")
        elif int(dir) > 195 and int(dir) < 255:
            dir_lst.append("SW")
        elif int(dir) >= 255 and int(dir) <= 285:
            dir_lst.append("W")
        elif int(dir) > 285 and int(dir) < 345:
            dir_lst.append("NW")
    
    return dir_lst



def main():
    coordinates_lst = city_inp()
    prediction_days = days_inp()

    response = get_weather(coordinates_lst, prediction_days)
    results = response.json()
    pred_results_lst = results.get("daily")

    day_code_lst = pred_results_lst.get("time")
    temp_max_lst = pred_results_lst.get("temperature_2m_max")
    temp_min_lst = pred_results_lst.get("temperature_2m_min")
    prec_probability_lst = pred_results_lst.get("precipitation_probability_max")
    weather_code_lst = pred_results_lst.get("weather_code")
    weather_lst = wmo_decrypt(weather_code_lst)
    wind_direction_lst = pred_results_lst.get("wind_direction_10m_dominant")
    wind_direction_lst_words = direction_convertion(wind_direction_lst)
    wind_speed_lst = pred_results_lst.get("wind_speed_10m_max")


    for i in range(prediction_days):
        print(f"~ Prediction for {day_code_lst[i]} ~")
        print(weather_lst[i])
        print(f"Precipitation Probability: {prec_probability_lst[i]} %")
        print(f"Minimum temperature: {temp_min_lst[i]}, Maximum Temperature: {temp_max_lst[i]}")
        print(f"{wind_direction_lst_words[i]} Wind with a maximum speed of {wind_speed_lst[i]} km/h")
        print("~ ~ ~ ~ ~")

    



main()