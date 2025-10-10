import tkinter as tk
from tkinter import ttk
import os
import re

root = tk.Tk()
root.title("VFS")
root.geometry("800x600")
root.resizable(True, True)

mapping = {
        "HOME": "USERPROFILE",
        "USER": "USERNAME",
        "TMP": "TEMP"
    }
for var_name, win_var in mapping.items():
    if var_name not in os.environ:
        os.environ.setdefault(var_name, os.environ.get(win_var, ""))

def show_messege():
    text = entry.get()
    if not text.strip():  
        return
    
    expanded_text = os.path.expandvars(text)
    words = expanded_text.split()

    if (words[0] == "exit") and (len(words) == 1):
        exit(0)
    if (words[0] == "ls") or (words[0] == "cd"):
        out_arg = f">> command: {words[0]}  args: {words[1:]}\n"
        text_widget.insert("end", out_arg)
    else:
        text_widget.insert("end", ">> Unknown command \n")
        
    text_widget.see("end")  
    entry.delete(0, tk.END)


frame = tk.Frame(root, background="white")
frame.pack(fill="both", expand=True)

text_widget = tk.Text(frame,foreground="green", wrap="word", undo=True, background="black", font=("Consolas", 13))
entry = ttk.Entry(frame, font=("Consolas", 15))
scrollbar = tk.Scrollbar(frame, orient="vertical", background="grey", command=text_widget.yview)
#button = tk.Button(frame, text="Enter", command=show_messege)

text_widget.config(yscrollcommand=scrollbar.set)

text_widget.grid(row=0, column=0, sticky="nsew")
entry.grid(row=1, column=0, sticky="ew")
scrollbar.grid(row=0, column=1, sticky="ns") 
#button.grid(row=1, column=1, padx=3)

frame.columnconfigure(0, weight=1)
frame.rowconfigure(0, weight=1)
frame.rowconfigure(0, weight=1)

entry.bind("<Return>", lambda event: show_messege())
entry.focus()

root.mainloop()



