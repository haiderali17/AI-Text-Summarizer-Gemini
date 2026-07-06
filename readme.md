# AI Text Summarizer
AI Text Summarizer is a Python automation project that uses Google Gemini AI to summarize long text automatically.

## Features
- Reads text from a file
- Sends text to Gemini AI
- Generates AI summary
- Saves output automatically
- Secure API key management using .env
- Modular code structure

## Tech Stack
- Python
- Google Gemini API
- python-dotenv

## Project Structure
AI_Text_Summarizer_Pro

Data/
- input.txt
- summary.txt

Services/
- AI_service.py

Utils/
- file_handler.py

main.py

## How It Works
1. User adds long text into input.txt
2. Python reads the input file
3. Gemini AI generates summary
4. Summary is saved into summary.txt


## Setup
Install dependencies:

pip install -r requirements.txt
Create .env file:
GEMINI_API_KEY=your_api_key_here


Run:
python main.py