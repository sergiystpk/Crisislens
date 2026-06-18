# CrisisLens

AI-powered humanitarian crisis monitoring desktop application built with Python, OpenAI, NewsAPI, and CustomTkinter.

## Overview

CrisisLens helps users quickly assess humanitarian and geopolitical situations in different countries.

The application combines:

- Live news headlines
- AI-generated crisis analysis
- Risk assessment
- Actionable recommendations

Users enter a country name and receive a structured report generated from current information.

---

## Features

- Real-time news collection
- AI-powered crisis analysis
- Humanitarian risk assessment
- Country-specific recommendations
- Desktop application interface
- Modern dark-themed UI

---

## Screenshot

![CrisisLens](screenshot.png)

---

## Tech Stack

### Backend

- Python
- OpenAI API
- Requests
- Python-dotenv

### Desktop UI

- CustomTkinter

### External APIs

- OpenAI API
- NewsAPI

---

## Project Structure

```
crisislens/

├── main.py
├── .env
├── requirements.txt
├── screenshot.png
├── README.md
└── .gitignore
```

---

## Installation

Clone repository:

```bash
git clone https://github.com/YOUR_USERNAME/crisislens.git
cd crisislens
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create `.env`

```env
OPENAI_API_KEY=your_key
NEWS_API_KEY=your_key
```

Run application:

```bash
python main.py
```

---

## Example Workflow

Input:

```
Denmark
```

Output:

- Latest news headlines
- Current situation analysis
- Risk level assessment
- Key concerns
- Recommendations

---

## AI Usage

OpenAI is used to:

- Analyze current events
- Evaluate humanitarian risks
- Summarize information
- Generate structured crisis reports
- Provide actionable recommendations

The AI report is generated dynamically based on real-time news data.

---

## Why I Built This

I wanted to explore how AI can transform large amounts of public information into concise and actionable insights.

The project demonstrates practical AI integration, API consumption, desktop application development, and prompt engineering.

---

## Future Improvements

- Interactive world map
- Historical trend analysis
- Export reports to PDF
- Multi-language support
- Automatic crisis alerts
- Country comparison mode

---

## Author

Sergiy Stepyuk