import requests
import sys

API_KEY = "736f691e71a96017975866f976f805ef"

def get_weather(city):
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {"q": city, "appid": API_KEY, "units": "metric", "lang": "ru"}
    try:
        session = requests.Session()
        session.trust_env = False
        response = session.get(url, params=params, timeout=10)
        
        if response.status_code == 401:
            print("Ошибка: Неверный API-ключ")
            return None
        elif response.status_code == 404:
            print("Ошибка: Город не найден")
            return None
            
        response.raise_for_status()
        data = response.json()
        
        weather_info = {
            "City": data.get("name"),
            "Temperature": data.get("main", {}).get("temp"),
            "Description": data.get("weather", [{}])[0].get("description"),
            "Humidity": data.get("main", {}).get("humidity"),
            "Wind speed": data.get("wind", {}).get("speed")
        }
        return weather_info
        
    except requests.exceptions.Timeout:
        print("Ошибка: Превышено время ожидания ответа от сервера (таймаут).")
        return None
    except requests.exceptions.RequestException as e:
        print(f"Ошибка HTTP: {e}")
        return None

def main():
    if len(sys.argv) > 1:
        city = " ".join(sys.argv[1:])
    else:
        city = input("Введите город (по умолчанию Moscow): ").strip()
        if not city:
            city = "Moscow"
            
    weather_data = get_weather(city)
    
    if weather_data:
        print(f"\nПогода в городе {weather_data['City']}:")
        print(f"Температура: {weather_data['Temperature']}°C")
        if weather_data['Description']:
            print(f"Описание: {weather_data['Description'].capitalize()}")
        print(f"Влажность: {weather_data['Humidity']}%")
        print(f"Скорость ветра: {weather_data['Wind speed']} м/с")

if __name__ == "__main__":
    main()
