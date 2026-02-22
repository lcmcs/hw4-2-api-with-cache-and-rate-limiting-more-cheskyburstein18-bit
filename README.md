# Travel Info Finder

A Python application that displays weather and country info for any city worldwide.

---

## Setup

**Requirements:** Python 3.9+, pip

### Installation

1. Install dependencies:
   `pip install requests python-dotenv`
2. Create your own free API key at openweathermap.org
3. Create a `.env` file in the project root:
   `OPENWEATHER_API_KEY=your_key_here`

---

## Usage

Run the program:

`python travel_info.py`

Enter any city name when prompted.

---

## APIs Used

- **OpenWeather API** — Current weather data
- **REST Countries API** — Country information (no key required)

---

## Notes

Responses are cached in memory to avoid redundant API calls.
A `.env` file is required to run this project. See Installation above.
For an easy way to implement repeated city requests without running the program
again, simply put the `main` call inside a `while True:` loop, or change
condition as desired.