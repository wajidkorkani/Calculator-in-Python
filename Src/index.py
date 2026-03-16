import customtkinter as ctk

root = ctk.CTk()
root.title("Calculator")
root.configure(bg="black")
root.geometry("400x300")
entry = ctk.CTkEntry(root, width=1200, height=150, font=("Arial", 40), fg_color="orangered", text_color="white", justify="center")
entry.pack(pady=20, padx=60)
button_frame = ctk.CTkFrame(root, fg_color="gray")
button_frame.pack(pady=20, padx=60, fill="both", expand=True)

button = ctk.CTkButton(button_frame, text=str(1), width=100, height=100, font=("Arial", 20), fg_color="black", text_color="white")
button.pack(side="left", padx=5, pady=5)
button = ctk.CTkButton(button_frame, text=str(2), width=100, height=100, font=("Arial", 20), fg_color="black", text_color="white")
button.pack(side="left", padx=5, pady=5)
button = ctk.CTkButton(button_frame, text=str(3), width=100, height=100, font=("Arial", 20), fg_color="black", text_color="white")
button.pack(side="left", padx=5, pady=5)

root.mainloop()
