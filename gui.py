import tkinter as tk
from weather import get_weather
from datetime import datetime
from utils import get_weather_icon

# Create the main window
window = tk.Tk()



# Set the window title
window.title("Anshu's Weather App")

# Set the window size
window.geometry("700x500")
window.configure(bg="#E3F2FD")
window.resizable(False,False)

title_label = tk.Label(window, text="🌤 Weather Dashboard", font=("Arial",22,"bold"),bg="#E3F2FD",fg="#1565C0")
title_label.pack(pady=20)

entry = tk.Entry(window, width=30,
                 font=("Arial",20),
                 justify="center")
entry.pack(pady=10)


def display_weather(data):
    condition = data["weather"][0]["description"].title()
    icon = get_weather_icon(condition)


    weather_text = (
        f"🌍 City: {data['name']}\n"
        f"🌡️ Temperature: {data['main']['temp']} °C\n"
        f"💧 Humidity: {data['main']['humidity']}%\n"
        f"🌥️ Condition: {data['weather'][0]['description'].title()}"
        f"🤗 Feels Like: {data['main']['feels_like']} °C\n"
        f"💨 Wind Speed: {data['wind']['speed']:.1f} m/s"
        f"👁️ Visibility: {data['visibility']/1000} km\n"
        f"{icon} Condition: {condition}\n"
        f" Longitude: {data['coord']['lon']}\n"
        f" Latitude: {data['coord']['lat']}"
    )

    result_label.config(text=weather_text)


def button_clicked():
    city = entry.get().strip()

    if city == "":
        result_label.config(text="Please enter a city name.")
        return

    result_label.config(text="🔍 Searching...")
    window.update()

    try:
        data=get_weather(city)
    except Exception as e:
     result_label.config(text=f"⚠️ Error: {e}")
     return

    if not data:
        result_label.config(text="❌ City not found.")
        return

    display_weather(data)
    entry.delete(0, tk.END)
    entry.focus()

def enter_pressed(event):
     button_clicked()
     
entry.bind("<Return>",enter_pressed)

button = tk.Button(window, text="🔍Get Weather",command=button_clicked,
                   font=("Arial",12,"bold"),bg="#2196F3",fg="white",
                   padx=15,pady=5)
button.pack(pady=10)

info_label=tk.Label(window, text="Enter a city to see the current weather.")
info_label.pack()

result_label=tk.Label(window, text="Weather information will appear here.",
                       font=("Arial",13), 
                       bg="#E3F2FD",  justify="left",
                       anchor="w")
result_label.pack(pady=20)

footer=tk.Label(window,text="Made with ❤️ using Python",
                      font=("Arial",10),
                      bg="#E3F2FD",
                      fg="gray")

footer.pack(pady=20,side="bottom")




# Start the GUI event loop
window.mainloop()