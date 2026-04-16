import tkinter as tk
from threading import Thread
from jarvis import listen, speak, execute_command, get_ai_response

running = False

# =========================
# GUI FUNCTIONS
# =========================
def update_text(text):
    output_box.config(state=tk.NORMAL)
    output_box.insert(tk.END, text + "\n")
    output_box.config(state=tk.DISABLED)
    output_box.see(tk.END)

def jarvis_loop():
    global running
    speak("Jarvis ready hai bhai 😎")

    while running:
        update_text("🎤 Listening...")
        text = listen()

        if not text:
            continue

        update_text(f"🧑 You: {text}")

        if "exit" in text:
            speak("Bye bhai")
            running = False
            break

        command = execute_command(text)
        if command:
            update_text(f"🤖 Jarvis: {command}")
            speak(command)
            continue

        reply = get_ai_response(text)
        update_text(f"🤖 Jarvis: {reply}")
        speak(reply)

# =========================
# BUTTON FUNCTIONS
# =========================
def start_jarvis():
    global running
    if not running:
        running = True
        Thread(target=jarvis_loop).start()

def stop_jarvis():
    global running
    running = False
    speak("Jarvis stopped")

# =========================
# GUI DESIGN
# =========================
root = tk.Tk()
root.title("Jarvis AI Assistant")
root.geometry("500x600")
root.configure(bg="black")

title = tk.Label(root, text="JARVIS", font=("Helvetica", 24, "bold"), fg="cyan", bg="black")
title.pack(pady=10)

output_box = tk.Text(root, height=25, width=60, bg="black", fg="white")
output_box.pack(pady=10)
output_box.config(state=tk.DISABLED)

start_btn = tk.Button(root, text="Start", command=start_jarvis, bg="green", fg="white", width=10)
start_btn.pack(pady=5)

stop_btn = tk.Button(root, text="Stop", command=stop_jarvis, bg="red", fg="white", width=10)
stop_btn.pack(pady=5)

root.mainloop()