import customtkinter as ctk
import requests
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

NEWS_API_KEY = os.getenv("NEWS_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=OPENAI_API_KEY)

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# =====================================
# APP
# =====================================

app = ctk.CTk()
app.title("CrisisLens")
app.geometry("900x700")

# =====================================
# ANALYZE FUNCTION
# =====================================

def analyze():

    country = country_entry.get().strip()

    if not country:
        report_box.delete("1.0", "end")
        report_box.insert(
            "end",
            "Please enter a country."
        )
        return

    news_box.delete("1.0", "end")
    report_box.delete("1.0", "end")

    try:

        news_url = (
            f"https://newsapi.org/v2/everything?"
            f"q={country}&"
            f"language=en&"
            f"sortBy=publishedAt&"
            f"pageSize=5&"
            f"apiKey={NEWS_API_KEY}"
        )

        response = requests.get(news_url)
        data = response.json()

        articles = data.get("articles", [])

        if not articles:

            report_box.insert(
                "end",
                f"No recent news found for {country}."
            )

            return

        news_text = ""

        for article in articles:

            title = article.get("title", "")
            description = article.get("description", "")

            news_box.insert(
                "end",
                f"• {title}\n\n"
            )

            news_text += (
                f"Title: {title}\n"
                f"Description: {description}\n\n"
            )

        prompt = f"""
You are a humanitarian crisis analyst.

Country: {country}

Recent news:

{news_text}

Generate:

Risk Level:
(Low / Medium / High)

Current Situation:

Key Concerns:

Recommendations:

IMPORTANT:
Use plain text.
No markdown.
No symbols like ### or **.
Maximum 250 words.
"""

        completion = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": "You are an experienced humanitarian crisis analyst."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        report = completion.choices[0].message.content

        report_box.insert(
            "end",
            report
        )

        report_upper = report.upper()


    except Exception as e:

        report_box.insert(
            "end",
            f"Error:\n\n{str(e)}"
        )

# =====================================
# HEADER
# =====================================

title = ctk.CTkLabel(
    app,
    text="CrisisLens",
    font=("Arial", 32, "bold")
)

title.pack(pady=(15, 5))

subtitle = ctk.CTkLabel(
    app,
    text="AI-Powered Humanitarian Crisis Monitoring",
    font=("Arial", 14)
)

subtitle.pack(pady=(0, 10))

# =====================================
# SEARCH BAR
# =====================================

search_frame = ctk.CTkFrame(
    app,
    fg_color="transparent"
)

search_frame.pack(pady=10)

country_entry = ctk.CTkEntry(
    search_frame,
    width=450,
    height=40,
    placeholder_text="Enter country or region..."
)

country_entry.pack(
    side="left",
    padx=10
)

analyze_button = ctk.CTkButton(
    search_frame,
    text="Analyze Crisis",
    command=analyze,
    width=180,
    height=40
)

analyze_button.pack(
    side="left"
)


# =====================================
# NEWS SECTION
# =====================================

news_title = ctk.CTkLabel(
    app,
    text="Latest Headlines",
    font=("Arial", 18, "bold")
)

news_title.pack()

news_box = ctk.CTkTextbox(
    app,
    width=800,
    height=120
)

news_box.pack(pady=5)

# =====================================
# REPORT SECTION
# =====================================

report_title = ctk.CTkLabel(
    app,
    text="AI Crisis Report",
    font=("Arial", 18, "bold")
)

report_title.pack()

report_box = ctk.CTkTextbox(
    app,
    width=800,
    height=250
)

report_box.pack(pady=5)

# =====================================
# START APP
# =====================================

app.mainloop()