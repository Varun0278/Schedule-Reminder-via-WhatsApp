# WhatsApp Schedule Reminder
### A Personal Automated Assistant

## The Story

I realized I wasn't being as productive as I wanted to be. I kept skipping my schedules, missing workout timings, and forgetting small daily tasks because I would get distracted or lose track of time. I needed a push—something that would notify me exactly when I needed to do something, without me having to constantly check a calendar app or a to-do list.

Since I am always on WhatsApp, I decided to build a solution that brings my schedule to me. I created this project to act as a strict personal assistant that ensures I stick to my routine. It has significantly improved my daily discipline, and now I never miss a task.

## How It Works

This program acts as a Headless Robot. It runs a Google Chrome browser in the background (invisible to you) and operates WhatsApp Web just like a human would.

1.  The Setup: You define your day in a simple CSV file (Time + Task).
2.  The Loop: The script runs continuously, checking the current time against your schedule every second.
3.  The Action: When the time matches, it automatically opens the specific chat and types out your reminder.
4.  The Result: You get a notification on your phone from your own number (or a secondary number), prompting you to act.

Why this is special:
Most WhatsApp bots require expensive Business APIs or charge per message. This project uses Selenium Automation to interact with the web interface directly, making it completely free and unlimited.

## Repository Structure

```markdown
├── files/
│   ├── change.py                # Settings: Stores the "XPath" code to find the send button
│   └── optional.py              # Experiments: A testing file for other libraries
├── whatsapp_session/            # Memory: Keeps you logged in so you don't scan QR codes daily
├── main.py                      # The Brain: The main script that runs the timer and sends messages
└──schedule_example.csv          # The Plan: A simple list containing your times and tasks
```
-----

## 🚀 Getting Started Guide

### Step 1: Install the Requirements

You need Python installed on your computer. Once you have that, open your terminal and install the necessary libraries:

```bash
pip install selenium pandas schedule
```

### Step 2: Create Your Schedule

Open the file named `schedule.csv`. You will see columns for Hour, Minute, Task, and Phone Number. Add your daily tasks here.

  * *Note: Use 24-hour format (e.g., 13 for 1 PM).*

### Step 3: Connect WhatsApp (One-Time Setup)

1.  Open `main.py`.
2.  Find line 20: `chrome_options.add_argument("--headless")`.
3.  Add a `#` symbol at the start of that line to comment it out.
4.  Run the script. A browser will open.
5.  Scan the QR code with your phone to log in.
6.  Once your chats load, close the script.

### Step 4: Run in Background

1.  Go back to `main.py` and remove the `#` from line 20.
2.  Run the script again.
3.  That's it\! The bot is now running silently in the background.

-----

## 🔧 Common Issues & Fixes

**Problem:** The bot types the message but does not send it.
**Reason:** WhatsApp Web updates their website code often, so the "Send Button" might have changed its internal ID.
**Fix:**

1.  Open WhatsApp Web in your browser and right-click the "Send" button.
2.  Select **Inspect**.
3.  Right-click the highlighted code and select **Copy \> Copy XPath**.
4.  Paste this new code into `files/change.py`.

-----

## ⚠️ Disclaimer

I created this project strictly for my **own personal use** to improve my productivity.

  * **Policy Warning:** Automated messaging is generally not allowed under WhatsApp's Terms of Service.
  * **Use at your own risk:** If you use this tool for spamming, bulk messaging, or aggressive marketing, your number **will likely be banned**.
  * **Responsibility:** I am not responsible for any banned accounts or issues arising from the use of this code. Do not use this in a wrong or malicious way.

-----

## 👤 Author

**Varun**

If you have questions about how I built this, or if you found a bug in the code, feel free to reach out. I'm always open to questions to make this project better\!

**DM me on Instagram:**
https://www.instagram.com/sykiro.278/
