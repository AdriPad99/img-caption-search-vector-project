import tkinter as tk
from tkinter import filedialog

def user_select_directory() -> str:

    root = tk.Tk()
    root.withdraw()

    directory = filedialog.askdirectory(title="Select a Directory")
    
    return directory