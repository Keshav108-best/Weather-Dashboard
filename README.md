# 🌤 Weather Dashboard

A desktop weather application built with **Python** and **Tkinter** that fetches real-time weather information using the OpenWeather API.

---

## 📸 Screenshot

(Add a screenshot of your application here after uploading to GitHub.)

---

## ✨ Features

- 🌍 Search weather by city
- 🌡️ Displays temperature
- 💧 Displays humidity
- 💨 Displays wind speed
- 👁️ Shows visibility
- 🌥️ Displays weather condition
- ⌨️ Press Enter to search
- ❌ Error handling for invalid cities
- 🎨 Clean Tkinter GUI
- 📦 Windows executable (.exe)

---

## 🛠 Technologies Used

- Python
- Tkinter
- Requests
- OpenWeather API
- PyInstaller

---

## 📁 Project Structure

```
Weather App/
│
├── gui.py
├── weather.py
├── utils.py
├── config.py
├── weather.ico
├── requirements.txt
├── README.md
└── Python_Notes.md
```

---

## ▶️ How to Run

1. Clone the repository.
2. Install the required package:

```bash
pip install -r requirements.txt
```

3. Run:

```bash
python gui.py
```

---

## 📦 Build EXE

```bash
python -m PyInstaller --onefile --windowed --icon=weather.ico gui.py
```

---

## 👨‍💻 Author

Developed by **Anshu Raj Singh**