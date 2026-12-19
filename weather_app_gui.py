import requests
from tkinter import *
from tkinter import messagebox

# Function to get weather
def get_weather():
    city = city_entry.get()
    api_key = "7fb0f51bf6a714ce0087a8eba023b2b5"  # Replace with your OpenWeatherMap API key
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    try:
        response = requests.get(url)
        data = response.json()

        if data["cod"] == 200:
            city_name = data["name"]
            temp = data["main"]["temp"]
            weather_desc = data["weather"][0]["description"]
            humidity = data["main"]["humidity"]
            pressure = data["main"]["pressure"]
            wind = data["wind"]["speed"]

            weather_info = (
                f"City: {city_name}\n"
                f"Temperature: {temp}°C\n"
                f"Weather: {weather_desc}\n"
                f"Humidity: {humidity}%\n"
                f"Pressure: {pressure} hPa\n"
                f"Wind Speed: {wind} m/s"
            )
            result_label.config(text=weather_info)

        else:
            messagebox.showerror("Error", f"City not found: {city}")
    except Exception as e:
        messagebox.showerror("Error", str(e))

# GUI setup
root = Tk()
root.title("Weather App")
root.geometry("400x350")
root.config(bg="#DFF6FF")

Label(root, text="Enter City Name:", font=("Arial", 12, "bold"), bg="#DFF6FF").pack(pady=10)
city_entry = Entry(root, font=("Arial", 12))
city_entry.pack(pady=5)

Button(root, text="Get Weather", font=("Arial", 12), command=get_weather).pack(pady=10)

result_label = Label(root, text="", font=("Arial", 12), bg="#DFF6FF", justify=LEFT)
result_label.pack(pady=15)

root.mainloop()