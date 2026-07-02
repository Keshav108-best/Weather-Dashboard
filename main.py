from weather import get_weather


def display_weather(data):
    print("=" * 45)
    print("          WEATHER REPORT")
    print("=" * 45)

    print(f"City         : {data['name']}")
    print(f"Country      : {data['sys']['country']}")
    print(f"Temperature  : {data['main']['temp']} °C")
    print(f"Feels Like   : {data['main']['feels_like']} °C")
    print(f"Min Temp     : {data['main']['temp_min']} °C")
    print(f"Max Temp     : {data['main']['temp_max']} °C")
    print(f"Humidity     : {data['main']['humidity']} %")
    print(f"Pressure     : {data['main']['pressure']} hPa")
    print(f"Visibility   : {data['visibility'] / 1000} km")
    print(f"Wind Speed   : {data['wind']['speed']} m/s")
    print(f"Condition    : {data['weather'][0]['description'].title()}")

    print("=" * 45)
def main():
    city = input("Enter city name: ")

    data = get_weather(city)

    if data:
        try:
            display_weather(data)
        except KeyError as e:
            print(f"Missing key in weather data: {e}")
        except Exception as e:
            print(f"Unexpected error: {e}")
    else:
        print("\n❌ Sorry! We couldn't find that city.")
        print("Please check the spelling and try again.")


    main()