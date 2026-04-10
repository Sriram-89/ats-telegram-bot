# 🤖 ATS Resume Checker Bot (Telegram)

A Telegram bot that analyzes resumes and provides an ATS (Applicant Tracking System) score with improvement suggestions.

---

## 🚀 Features

* 📄 Upload Resume (PDF/DOCX)
* 📊 Get ATS Score instantly
* 🎯 Job Description (Optional) for accurate scoring
* 🔍 Keyword & Skill analysis
* 💡 Suggestions to improve resume
* 🔁 Re-upload option for better results

---

## 🧠 How It Works

1. User uploads resume
2. (Optional) User provides job description
3. Bot extracts text from resume
4. Compares keywords & structure
5. Generates ATS score (out of 100)
6. Provides improvement suggestions

---

## 📂 Project Structure

ats-bot/
│── bot.py
│── requirements.txt
│── README.md

---

## ⚙️ Installation (Local Setup)

1. Clone repository

```bash
git clone https://github.com/your-username/ats-telegram-bot.git
cd ats-telegram-bot
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run bot

```bash
python bot.py
```

---

## 🔐 Environment Variables

Create environment variable:

```
BOT_TOKEN=your_telegram_bot_token
```

---

## 🌐 Deployment (Render)

1. Push code to GitHub
2. Connect repo to Render
3. Set:

   * Build Command: `pip install -r requirements.txt`
   * Start Command: `python bot.py`
4. Add Environment Variable:

   * `BOT_TOKEN`

---

## 🧪 Usage

* Type `/start`
* Upload resume
* (Optional) Provide job description
* Or type `/skip`

---

## 📊 Example Output

```
ATS Score: 78/100

✔ Strong skills match  
❌ Missing keywords: Docker, APIs  

💡 Suggestions:
- Improve project descriptions
- Add relevant tools
```

---

## ⚠️ Note

* Without job description → general ATS score
* With job description → accurate job-specific score

---

## 🔮 Future Improvements

* 🔍 Missing keyword detection
* 📊 Section-wise scoring
* 🤖 AI-based suggestions
* 📈 Resume improvement tracking

---

## 🙌 Author

Developed by Sriramreddy 🚀

---

## ⭐ Support

If you like this project, give it a ⭐ on GitHub!
