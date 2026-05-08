# # import tkinter as tk
# # from tkinter import messagebox, scrolledtext
# # import pickle
# # import numpy as np
# # from tensorflow.keras.preprocessing.sequence import pad_sequences

# # # Load the trained model and tokenizer
# # try:
# #     model = pickle.load(open("DL/neuralnetwork/model.pkl", "rb"))
# #     tokenizer = pickle.load(open("DL/neuralnetwork/tokenizer.pkl", "rb"))
# # except FileNotFoundError:
# #     messagebox.showerror("Error", "Model or tokenizer file not found!")
# #     exit()

# # def predict_news():
# #     """Function to classify input text as Real or Fake News."""
# #     news_text = news_entry.get("1.0", "end-1c").strip()

# #     if news_text == "":
# #         messagebox.showerror("Error", "Please enter some text.")
# #         return

# #     # Tokenize and pad input text
# #     seq = tokenizer.texts_to_sequences([news_text])
# #     padded_seq = pad_sequences(seq, maxlen=500, padding='post', truncating='post')

# #     # Predict
# #     prediction = model.predict(padded_seq)[0][0]

# #     # Display Result
# #     if prediction > 0.5:
# #         result_label.config(text="✅ Real News", fg="green")
# #     else:
# #         result_label.config(text="❌ Fake News", fg="red")

# # # Initialize Tkinter Window
# # root = tk.Tk()
# # root.title("Fake News Detector")
# # root.geometry("600x500")
# # root.configure(bg="#f0f0f0")

# # # Title Label
# # title_label = tk.Label(root, text="📰 Fake News Detector", font=("Arial", 16, "bold"), bg="#f0f0f0")
# # title_label.pack(pady=10)

# # # News Entry Box (Scrolled Text for larger input)
# # news_entry = scrolledtext.ScrolledText(root, height=10, width=60, wrap=tk.WORD)
# # news_entry.pack(pady=10)

# # # Predict Button
# # predict_button = tk.Button(root, text="🔍 Check News", font=("Arial", 12, "bold"), bg="#4CAF50", fg="white", command=predict_news)
# # predict_button.pack(pady=10)

# # # Result Label
# # result_label = tk.Label(root, text="", font=("Arial", 14, "bold"), bg="#f0f0f0")
# # result_label.pack(pady=20)

# # # Run Tkinter App
# # root.mainloop()

import tkinter as tk
from tkinter import messagebox, scrolledtext
import pickle
import numpy as np
from tensorflow.keras.preprocessing.sequence import pad_sequences

# Load the trained model and tokenizer
try:
    model = pickle.load(open("DL/neuralnetwork/model1.5", "rb"))
    tokenizer = pickle.load(open("DL/neuralnetwork/tokenizer1.pkl", "rb"))
except FileNotFoundError:
    messagebox.showerror("Error", "Model or tokenizer file not found!")
    exit()

def predict_news():
    """Function to classify input text as Real or Fake News."""
    news_text = news_entry.get("1.0", "end-1c").strip()

    if news_text == "":
        messagebox.showerror("Error", "Please enter some text.")
        return

    # Tokenize and pad input text
    seq = tokenizer.texts_to_sequences([news_text])
    padded_seq = pad_sequences(seq, maxlen=500, padding='post', truncating='post')

    # Predict
    prediction = model.predict(padded_seq)[0][0]

    # Print the raw prediction score
    print(f"Raw Prediction Score: {prediction}")

    # Adjust threshold if needed (default is 0.5)
    # threshold = 0.7  # Try increasing it
    # if prediction > threshold:
    #     result_label.config(text="✅ Real News", fg="green")
    # else:
    #     result_label.config(text="❌ Fake News", fg="red")



    # threshold = 0.45  # Adjust this value
    # if prediction > threshold:
    #    result_label.config(text="Real News", fg="#2f4157")
    # else:
    #     result_label.config(text="Fake News", fg="#2f4157")

# Initialize Tkinter Window
root = tk.Tk()
root.title("Fake News Detector")
root.geometry("700x400")
root.resizable(False, False)

root.configure(bg="#f4efeb")

# Title Label
title_label = tk.Label(root, text="Fake News Detector", font=("Arial", 16, "bold"), bg="#f4efeb",fg="#2f4157")
title_label.pack(pady=20)

# News Entry Box (Scrolled Text for larger input)
news_entry = scrolledtext.ScrolledText(root, height=8, width=50, wrap=tk.WORD, bg="#577c8e", fg="#f4efeb", font=("Arial", 12, "bold"))

news_entry.pack(pady=10)

# Predict Button
predict_button = tk.Button(root, text="🔍 Check News", font=("Arial", 14, "bold"), bg="#2f4157", fg="#f4efeb", command=predict_news)
predict_button.pack(pady=20)

# Result Label
result_label = tk.Label(root, text="", font=("Arial", 14, "bold"), bg="#f4efeb")
result_label.pack(pady=10)

# Run Tkinter App
root.mainloop()


