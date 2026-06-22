import tkinter as tk


root = tk.Tk()
root.title("Basic Python UI")
root.geometry("300x150")

hello_label = tk.Label(root, text="Hello, World!", font=("Segoe UI", 16))
hello_label.pack(expand=True)

root.mainloop()