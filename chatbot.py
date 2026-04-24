import requests
import json
import tkinter as tk
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
with open("dataset.json", "r", encoding="utf-8") as f:
    data = json.load(f)

questions = [item["pertanyaan"] for item in data]
answers = [item["jawaban"] for item in data]

# NLP
vectorizer = TfidfVectorizer(ngram_range=(1,2))
X = vectorizer.fit_transform(questions)

# API
def ambil_info_kampus():
    try:
        url = "http://127.0.0.1:5000/api/kampus"
        res = requests.get(url)
        data = res.json()

        return f"""Jadwal: {data['jadwal']}
Prodi: {', '.join(data['prodi'])}
Fasilitas: {', '.join(data['fasilitas'])}
Lokasi: {data['lokasi']}"""
    except:
        return "❌ API tidak aktif"

# Response
def chatbot_response(user_text):
    user_lower = user_text.lower()

    # API dulu
    if "kampus" in user_lower or "jadwal terbaru" in user_lower:
        return ambil_info_kampus(), "api"

    # NLP
    user_vec = vectorizer.transform([user_lower])
    similarity = cosine_similarity(user_vec, X)

    index = similarity.argmax()
    score = similarity[0][index]

    if score > 0.3:
        return answers[index], "json"
    else:
        return "Maaf, saya belum mengerti.", "json"

# Kirim pesan
def send_message():
    user_text = entry.get()

    if user_text.strip() == "":
        return

    # USER (kanan)
    chat.insert(tk.END, f"{user_text}\n", "user")

    response, sumber = chatbot_response(user_text)

    # BOT
    if sumber == "api":
        chat.insert(tk.END, f"{response}\n\n", "bot_api")
    else:
        chat.insert(tk.END, f"{response}\n\n", "bot_json")

    entry.delete(0, tk.END)
    chat.see(tk.END)

# GUI
root = tk.Tk()
root.title("🤖 Chatbot AI Kampus")
root.geometry("550x650")

chat = tk.Text(root, font=("Arial", 12), wrap=tk.WORD, bg="#f1f5f9")
chat.pack(padx=10, pady=10, fill="both", expand=True)

# STYLE
chat.tag_configure("user",
                   justify="right",
                   background="#2563eb",
                   foreground="white",
                   lmargin1=100,
                   lmargin2=100,
                   rmargin=10,
                   spacing3=10)

chat.tag_configure("bot_json",
                   justify="left",
                   background="#e5e7eb",
                   foreground="black",
                   lmargin1=10,
                   lmargin2=10,
                   rmargin=100,
                   spacing3=10)

chat.tag_configure("bot_api",
                   justify="left",
                   background="#22c55e",
                   foreground="white",
                   lmargin1=10,
                   lmargin2=10,
                   rmargin=100,
                   spacing3=10)

frame = tk.Frame(root)
frame.pack(fill="x", padx=10, pady=10)

entry = tk.Entry(frame, font=("Arial", 12))
entry.pack(side="left", fill="x", expand=True, padx=(0,10))

btn = tk.Button(frame, text="Kirim", bg="#2563eb", fg="white",
                command=send_message)
btn.pack(side="right")

root.bind('<Return>', lambda event: send_message())

root.mainloop()