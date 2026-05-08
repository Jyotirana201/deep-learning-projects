# import pandas as pd
# from sklearn.model_selection import train_test_split

# # Load datasets
# true_df = pd.read_csv("DL/neuralnetwork/True.csv")  # Load true news
# fake_df = pd.read_csv("DL/neuralnetwork/Fake.csv")  # Load fake news

# # Add labels: 1 for true, 0 for fake
# true_df["label"] = 1
# fake_df["label"] = 0

# # Combine datasets
# df = pd.concat([true_df, fake_df], ignore_index=True)

# # Shuffle dataset
# df = df.sample(frac=1, random_state=42).reset_index(drop=True)

# # Split into X (text) and y (label)
# X = df["text"]  # Replace "text" with the actual column name containing news content
# y = df["label"]

# # Split data into training and testing sets
# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# print("Dataset loaded successfully!")
# print("Train set size:", len(X_train))
# print("Test set size:", len(X_test))

# import tkinter as tk
# from tkinter import messagebox, scrolledtext
# import pickle
# import numpy as np
# from tensorflow.keras.preprocessing.sequence import pad_sequences # type: ignore

# # Load the trained model and tokenizer
# try:
#     with open("DL/neuralnetwork/model1.pkl", "rb") as model_file:
#         model = pickle.load(model_file)

#     with open("DL/neuralnetwork/tokenizer1.pkl", "rb") as tokenizer_file:
#         tokenizer = pickle.load(tokenizer_file)

# except FileNotFoundError:
#     messagebox.showerror("Error", "Model or tokenizer file not found!")
#     exit()

# def predict_news():
#     """Function to classify input text as Real or Fake News."""
#     news_text = news_entry.get("1.0", "end-1c").strip()

#     if not news_text:
#         messagebox.showerror("Error", "Please enter some text.")
#         return

#     # Tokenize and pad input text
#     seq = tokenizer.texts_to_sequences([news_text])
#     padded_seq = pad_sequences(seq, maxlen=500, padding='post', truncating='post')

#     # Predict
#     raw_score = model.predict(padded_seq)[0][0]

#     # Print the raw prediction score
#     print(f"Raw Prediction Score: {raw_score}")

#     # Adjust threshold (default is 0.5)
#     threshold = 0.40
#     prediction = "✅ Real News" if raw_score >= threshold else "❌ Fake News"
#     color = "green" if raw_score >= threshold else "red"

#     # Update result label
#     result_label.config(text=prediction, fg=color)

# # Initialize Tkinter Window
# root = tk.Tk()
# root.title("Fake News Detector")
# root.geometry("700x400")
# root.resizable(False, False)
# root.configure(bg="#f4efeb")

# # Title Label
# title_label = tk.Label(root, text="📰 Fake News Detector", font=("Arial", 16, "bold"), bg="#f4efeb", fg="#2f4157")
# title_label.pack(pady=20)

# # News Entry Box (Scrolled Text for larger input)
# news_entry = scrolledtext.ScrolledText(root, height=8, width=50, wrap=tk.WORD, bg="#577c8e", fg="#f4efeb", font=("Arial", 12, "bold"))
# news_entry.pack(pady=10)

# # Predict Button
# predict_button = tk.Button(root, text="🔍 Check News", font=("Arial", 14, "bold"), bg="#2f4157", fg="#f4efeb", command=predict_news)
# predict_button.pack(pady=20)

# # Result Label
# result_label = tk.Label(root, text="", font=("Arial", 14, "bold"), bg="#f4efeb")
# result_label.pack(pady=10)

# # Run Tkinter App
# root.mainloop()
import tkinter as tk
from tkinter import messagebox, scrolledtext
import pickle
import json
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.preprocessing.text import tokenizer_from_json

# Load Model
try:
    model = load_model("DL/neuralnetwork/model1.h5")  # Ensure the model is saved in .h5 format
except FileNotFoundError:
    messagebox.showerror("Error", "Model file not found!")
    exit()

# Load Tokenizer
try:
    with open("DL/neuralnetwork/tokenizer.json") as f:
        tokenizer_json = json.load(f)
        tokenizer = tokenizer_from_json(tokenizer_json)
except FileNotFoundError:
    messagebox.showerror("Error", "Tokenizer file not found!")
    exit()

def predict_news():
    """Function to classify input text as Real or Fake News."""
    news_text = news_entry.get("1.0", "end-1c").strip()

    if not news_text:
        messagebox.showerror("Error", "Please enter some text.")
        return

    # Tokenize and pad input text
    seq = tokenizer.texts_to_sequences([news_text])
    padded_seq = pad_sequences(seq, maxlen=300, padding='post', truncating='post')  # Ensure same maxlen as training

    # Predict
    raw_score = model.predict(padded_seq)
    raw_score = float(raw_score[0])  # Ensure single float value

    # Print the raw prediction score
    print(f"Raw Prediction Score: {raw_score}")

    # Adjust threshold
    threshold = 0.50  # Fine-tune this if needed
    prediction = "✅ Real News" if raw_score >= threshold else "❌ Fake News"
    color = "green" if raw_score >= threshold else "red"

    # Update result label
    result_label.config(text=prediction, fg=color)

# Initialize Tkinter Window
root = tk.Tk()
root.title("Fake News Detector")
root.geometry("700x400")
root.resizable(False, False)
root.configure(bg="#f4efeb")

# Title Label
title_label = tk.Label(root, text="📰 Fake News Detector", font=("Arial", 16, "bold"), bg="#f4efeb", fg="#2f4157")
title_label.pack(pady=20)

# News Entry Box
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
