import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Reddit Clone Scroll Demo")
root.geometry("400x300")

# Create a scrollable frame
canvas = tk.Canvas(root)
scrollbar = ttk.Scrollbar(root, orient="vertical", command=canvas.yview)
scrollable_frame = ttk.Frame(canvas)

scrollable_frame.bind(
    "<Configure>",
    lambda e: canvas.configure(
        scrollregion=canvas.bbox("all")
    )
)

canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
canvas.configure(yscrollcommand=scrollbar.set)

# Add sample content
for i in range(50):
    ttk.Label(scrollable_frame, text=f"Post #{i+1} - Sample Reddit Content").pack(pady=2)

# Scroll to Top Button
def scroll_to_top():
    canvas.yview_moveto(0)

top_btn = ttk.Button(root, text="⬆️ Scroll to Top", command=scroll_to_top)
top_btn.pack(side="bottom", pady=10)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

root.mainloop()
