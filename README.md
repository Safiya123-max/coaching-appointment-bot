# Telegram Bot for Courtney Burton Coaching 🎯

An asynchronous Telegram bot designed for a professional career coach to automate client onboarding, present services, and manage direct marketing via smart broadcasting.

## 🚀 Key Features
* **Automated Onboarding:** Welcomes new users and introduces Courtney's coaching philosophy.
* **Service Portfolio & FAQ:** Provides quick access to pricing, session details, and frequently asked questions using clean HTML-formatted messages.
* **Seamless Scheduling:** Integrates with Calendly via WebApp for instant free Discovery Call bookings.
* **Smart Database Integration:** Automatically captures user Telegram IDs upon launch using `aiosqlite` with strict duplicate protection (`INSERT OR IGNORE`).
* **Admin Broadcasting System:** Features a dedicated admin-only panel for mass messaging with built-in `asyncio.sleep(0.05)` throttling to prevent Telegram rate-limit (flood) bans.

## 🛠 Tech Stack
* **Language:** Python 3.11+
* **Framework:** Aiogram 3.x (Async)
* **Database:** SQLite 3 / Aiosqlite
* **State Management:** FSM (Finite State Machine)
* **Environment Control:** Python-dotenv

## 🔧 Installation & Setup

1. Clone the repository:
   ```bash
   git clone [https://github.com/your-username/courtney-coaching-bot.git](https://github.com/your-username/courtney-coaching-bot.git)
   cd courtney-coaching-bot

2. Create and activate a virtual environment:   
python -m venv venv
.\venv\Scripts\Activate  # On Windows

3. Install dependencies:
pip install -r requirements.txt

4. Configure environment variables:
Create a .env file in the root directory based on .env.example and add your bot token and admin ID.

5. Run the bot:
python main.py