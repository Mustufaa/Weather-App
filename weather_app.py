import requests
import tkinter as tk
from tkinter import messagebox

API_KEY = "391e56098884f1f3b65e4d31f411a0c2"  # Replace with your actual API key
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather():
    city = city_entry.get()
    
    if not city:
        messagebox.showerror("Error", "Please enter a city name.")
        return
    
    params = {"q": city, "appid": API_KEY, "units": "metric"}
    response = requests.get(BASE_URL, params=params)

    if response.status_code == 200:
        data = response.json()
        weather_info = (
            f"City: {data['name']}\n"
            f"Temperature: {data['main']['temp']}°C\n"
            f"Weather: {data['weather'][0]['description'].title()}\n"
            f"Humidity: {data['main']['humidity']}%\n"
            f"Wind Speed: {data['wind']['speed']} m/s"
        )
        result_label.config(text=weather_info)
    else:
        messagebox.showerror("Error", "City not found. Please try again.")

# Creating GUI Window
root = tk.Tk()
root.title("Weather App")
root.geometry("400x300")

# UI Elements
tk.Label(root, text="Enter City:", font=("Arial", 14)).pack(pady=10)
city_entry = tk.Entry(root, font=("Arial", 14))
city_entry.pack(pady=5)

tk.Button(root, text="Get Weather", font=("Arial", 14), command=get_weather).pack(pady=10)
result_label = tk.Label(root, text="", font=("Arial", 12), justify="left")
result_label.pack(pady=10)

# Run the Tkinter event loop
root.mainloop()