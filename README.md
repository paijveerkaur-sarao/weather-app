# Weather Forecast Application (Python)
Weather Application using Python Tkinter and OpenWeatherMap API
A lightweight desktop GUI built with **Python**, **Tkinter**, and the **OpenWeatherMap API** to check live weather conditions for any city. Created during MCA 1st Year to practice API integration, JSON parsing, and clean desktop UI layout.

## What It Shows
- City name and current weather description
- Temperature (°C)
- Humidity (%)
- Atmospheric pressure (hPa)
- Wind speed (m/s)
- Pop-up alerts for blank inputs, invalid cities, or network/API errors

## Tech Stack
- **Language:** Python 3.13
- **GUI:** Tkinter
- **HTTP Client:** `requests`
- **Data Source:** OpenWeatherMap Current Weather API

## Quick Start
1. Clone the repository:
   ```bash
   git clone <your-repo-url>
   cd <your-repo-folder>
Install dependencies:
pip install -r requirements.txt
Add your API key to your environment (never hardcode it in source files):
Windows (PowerShell): $env:OPENWEATHER_API_KEY="your_api_key"
macOS / Linux: export OPENWEATHER_API_KEY="your_api_key"
Run the app:
python weather_app_gui.py
Limitations & Next Ideas
Requires an active internet connection and stays within free-tier API rate limits
Planned upgrades: weather icons, auto-detected location, multi-day forecast view, and unit toggle (°C / °F)
