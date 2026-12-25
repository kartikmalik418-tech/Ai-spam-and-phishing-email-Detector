
import tkinter as tk
from tkinter import messagebox
import os
import sys
import threading
import io
from contextlib import redirect_stdout

# =================================
# CONFIGURATION
# =================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODULES_DIR = os.path.join(BASE_DIR, "modules")

os.chdir(BASE_DIR)
sys.path.insert(0, MODULES_DIR)

BG = "#17212b"
PANEL = "#243447"
GREEN = "#00a884"
WHITE = "#ffffff"

# =================================
# WINDOW
# =================================

root = tk.Tk()
root.title("MailSentry-AI | Email Security")
root.geometry("1000x850")
root.minsize(800, 700)
root.configure(bg=BG)

# =================================
# HEADER
# =================================

header = tk.Frame(root, bg=BG)
header.pack(fill="x", padx=25, pady=15)

tk.Label(
    header,
    text="MAILSENTRY-AI",
    font=("Arial", 26, "bold"),
    bg=BG,
    fg="#00d6a3"
).pack()

tk.Label(
    header,
    text="AI-Powered Spam & Phishing Email Detector",
    font=("Arial", 12),
    bg=BG,
    fg=WHITE
).pack(pady=5)

# =================================
# SENDER INPUT
# =================================

sender_frame = tk.Frame(root, bg=BG)
sender_frame.pack(fill="x", padx=25, pady=8)

tk.Label(
    sender_frame,
    text="Sender Email Address:",
    font=("Arial", 12, "bold"),
    bg=BG,
    fg=WHITE
).pack(anchor="w")

sender_entry = tk.Entry(
    sender_frame,
    font=("Arial", 13),
    bg=WHITE,
    fg="#17212b",
    insertbackground="#17212b",
    relief="solid",
    bd=1
)

sender_entry.pack(fill="x", pady=8, ipady=8)

# =================================
# EMAIL CONTENT
# =================================

email_frame = tk.Frame(root, bg=BG)
email_frame.pack(fill="both", expand=True, padx=25, pady=8)

tk.Label(
    email_frame,
    text="Email Content:",
    font=("Arial", 12, "bold"),
    bg=BG,
    fg=WHITE
).pack(anchor="w", pady=(0, 8))

email_area = tk.Frame(email_frame, bg=WHITE)
email_area.pack(fill="both", expand=True)

email_text = tk.Text(
    email_area,
    font=("Arial", 12),
    bg=WHITE,
    fg="#17212b",
    insertbackground="#17212b",
    wrap="word",
    relief="flat",
    padx=10,
    pady=10
)

email_scroll = tk.Scrollbar(
    email_area,
    command=email_text.yview
)

email_text.configure(
    yscrollcommand=email_scroll.set
)

email_scroll.pack(side="right", fill="y")
email_text.pack(side="left", fill="both", expand=True)

# =================================
# STATUS
# =================================

status_label = tk.Label(
    root,
    text="Ready to scan emails.",
    font=("Arial", 10),
    bg=BG,
    fg="#00d6a3"
)

status_label.pack(pady=8)

# =================================
# RESULTS
# =================================

result_frame = tk.Frame(root, bg=BG)
result_frame.pack(fill="both", expand=True, padx=25, pady=8)

tk.Label(
    result_frame,
    text="SECURITY ANALYSIS REPORT",
    font=("Arial", 12, "bold"),
    bg=BG,
    fg=WHITE
).pack(anchor="w", pady=(0, 8))

result_area = tk.Frame(result_frame, bg=PANEL)
result_area.pack(fill="both", expand=True)

results_box = tk.Text(
    result_area,
    font=("Courier New", 11),
    bg=PANEL,
    fg="#00e6a8",
    insertbackground=WHITE,
    wrap="word",
    relief="flat",
    padx=10,
    pady=10,
    state="disabled"
)

result_scroll = tk.Scrollbar(
    result_area,
    command=results_box.yview
)

results_box.configure(
    yscrollcommand=result_scroll.set
)

result_scroll.pack(side="right", fill="y")
results_box.pack(side="left", fill="both", expand=True)

# =================================
# DISPLAY RESULTS
# =================================

def display_results(output):

    results_box.config(state="normal")

    results_box.delete("1.0", tk.END)
    results_box.insert(tk.END, output)

    results_box.config(state="disabled")

    status_label.config(
        text="Analysis completed successfully."
    )

    analyze_button.config(state="normal")


# =================================
# ERROR HANDLING
# =================================

def display_error(error):

    status_label.config(text="Analysis failed.")

    analyze_button.config(state="normal")

    messagebox.showerror(
        "Analysis Error",
        error
    )


# =================================
# AI ANALYSIS
# =================================

def run_analysis(email, sender):

    try:

        from security_engine import analyze_email

        output = io.StringIO()

        with redirect_stdout(output):
            analyze_email(email, sender)

        result = output.getvalue()

        root.after(
            0,
            lambda: display_results(result)
        )

    except Exception as error:

        error_message = str(error)

        root.after(
            0,
            lambda: display_error(error_message)
        )


# =================================
# ANALYZE FUNCTION
# =================================

def analyze():

    sender = sender_entry.get().strip()

    email = email_text.get(
        "1.0",
        "end-1c"
    ).strip()

    if not sender or not email:

        messagebox.showwarning(
            "Missing Information",
            "Enter sender address and email content."
        )

        return

    analyze_button.config(state="disabled")

    status_label.config(
        text="Analyzing email... Please wait."
    )

    results_box.config(state="normal")
    results_box.delete("1.0", tk.END)
    results_box.insert(
        tk.END,
        "Scanning email security...\n"
    )
    results_box.config(state="disabled")

    threading.Thread(
        target=run_analysis,
        args=(email, sender),
        daemon=True
    ).start()


# =================================
# BUTTON
# =================================

analyze_button = tk.Button(
    root,
    text="ANALYZE EMAIL",
    font=("Arial", 13, "bold"),
    bg=GREEN,
    fg=WHITE,
    activebackground="#087f65",
    activeforeground=WHITE,
    relief="flat",
    command=analyze,
    cursor="hand2"
)

analyze_button.pack(
    fill="x",
    padx=25,
    pady=15,
    ipady=8
)

# =================================
# START
# =================================

print("MailSentry-AI GUI started successfully.")

root.mainloop()
