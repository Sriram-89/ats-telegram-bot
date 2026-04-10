from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
import os
from PyPDF2 import PdfReader
from docx import Document

TOKEN = "8673514614:AAGKtE5smUUayDpIzzi91TZ2OQH6swnJEBQ"

# -------- FUNCTIONS --------

def extract_text(file_path):
    if file_path.endswith(".pdf"):
        reader = PdfReader(file_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text() or ""
        return text
    
    elif file_path.endswith(".docx"):
        doc = Document(file_path)
        return "\n".join([p.text for p in doc.paragraphs])
    
    return ""

def calculate_score(text):
    score = 0
    
    keywords = ["python", "java", "sql", "project", "developed", "git"]
    match_count = sum(1 for k in keywords if k in text.lower())
    score += (match_count / len(keywords)) * 40

    sections = ["education", "skills", "project"]
    sec_count = sum(1 for s in sections if s in text.lower())
    score += (sec_count / len(sections)) * 30

    if len(text) > 500:
        score += 30

    return int(score)

# -------- HANDLERS --------

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Welcome!\n\n📄 Upload your resume (PDF/DOCX)\n📋 Job description optional\n"
    )

async def handle_file(update: Update, context: ContextTypes.DEFAULT_TYPE):
    file = await update.message.document.get_file()
    file_path = f"resume_{update.message.from_user.id}.pdf"
    
    await file.download_to_drive(file_path)
    context.user_data["resume"] = file_path

    await update.message.reply_text(
        "✅ Resume received!\n\n📋 Upload job description or ⏭ type /skip to continue without JD"
    )

async def skip(update: Update, context: ContextTypes.DEFAULT_TYPE):
    file_path = context.user_data.get("resume")
    
    if not file_path:
        await update.message.reply_text("❌ Upload resume first")
        return
    
    text = extract_text(file_path)
    score = calculate_score(text)

    await update.message.reply_text(
        f"📊 ATS Score: {score}/100\n\n⚠ Based on general ATS standards\n"
        f"Thanks for using ATS Checker Bot!\n\n"
        f"🔁 You can upload another resume anytime\n"
        f"Type /start to begin again\n\n"
        f"💼 All the best for your career!"
    )

async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    jd = update.message.text
    file_path = context.user_data.get("resume")

    if not file_path:
        await update.message.reply_text("❌ Upload resume first")
        return

    resume_text = extract_text(file_path)

    jd_words = jd.lower().split()
    match = sum(1 for word in jd_words if word in resume_text.lower())

    score = min(100, int((match / len(jd_words)) * 100))

    await update.message.reply_text(
        f"📊 ATS Score: {score}/100\n\n🎯 Based on Job Description"
        f"🙏 Thanks for using ATS Checker Bot!\n\n"
        f"🔁 You can upload another resume anytime\n"
        f"Type /start to begin again\n\n"
        f"💼 All the best for your career!"

    )

# -------- APP SETUP --------

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("skip", skip))
app.add_handler(MessageHandler(filters.Document.ALL, handle_file))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))

# ✅ ALWAYS LAST
app.run_polling()