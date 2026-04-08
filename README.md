# Console Weather App

## Description
This is a simple Python console application that retrieves weather data using an API key stored in a .env file.

## Features
- Loads API key securely from a .env file
- Uses requests to fetch data
- Displays output in the console

## Requirements
- Python 3
- requests
- python-dotenv

## How to Run
1. Install required packages:
   pip install requests python-dotenv

2. Create a .env file in the project folder and add:
   OWM_API_KEY=your_api_key_here

3. Run the program:
   python main.py

## Notes
- The .env file is not included in this repository for security reasons.