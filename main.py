import tkinter as tk
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

faqs = {
    "What is CodeAlpha?": "CodeAlpha is an internship platform that provides virtual internships in various domains.",
    "How to apply for internship?": "You can apply through the CodeAlpha website by filling the application form.",
    "How long is the internship duration?": "The internship duration is usually 1 month.",
    "Is the internship paid?": "No, it is an unpaid virtual internship with a certificate.",
    "Will I get a certificate?": "Yes, you will get a certificate after completing the tasks successfully.",
    "How many tasks should I complete?": "You need to complete at least 2 or 3 tasks out of 4 tasks.",
    "Where should I submit my tasks?": "You should upload your code on GitHub and submit the link in the submission form.",
    "What technologies are used?": "Python, Tkinter, Scikit-learn and NLP techniques are used.",
    "Hello": "Hello! How can I help you?",
    "Thank you": "You are welcome!",
}

questions = list(faqs.keys())
vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(questions)

def get_answer(user_question):
    user_tfidf = vectorizer.transform([user_question])
    similarity = cosine_similarity(user_tfidf, tfidf_matrix)
    best_index = similarity.argmax()
    best_score = similarity[0][best_index]
    if best_score < 0.2:
        return "Sorry, I don't understand. Please ask another question."
    return faqs[questions[best_index]]

def send_message():
    user_text = entry.get().strip()
    if not user_text:
        return
    chat_box.insert(tk.END, "You: " + user_text + "\n")
    answer = get_answer(user_text)
    chat_box.insert(tk.END, "Bot: " + answer + "\n\n")
    entry.delete(0, tk.END)

root = tk.Tk()
root.title("FAQ Chatbot")
root.geometry("600x500")

tk.Label(root, text="FAQ Chatbot", font=("Arial", 18, "bold")).pack(pady=10)

chat_box = tk.Text(root, height=20, width=70)
chat_box.pack(pady=5)
chat_box.insert(tk.END, "Bot: Hello! Ask me anything about CodeAlpha.\n\n")

entry = tk.Entry(root, width=50, font=("Arial", 12))
entry.pack(pady=5)

tk.Button(root, text="Send", command=send_message, bg="blue", fg="white", font=("Arial", 12)).pack(pady=5)

root.mainloop()