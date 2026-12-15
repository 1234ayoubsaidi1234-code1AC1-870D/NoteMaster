

import tkinter as tk

from donnees import charger_groupe
from interface import NoteMasterApp


root = tk.Tk()

groupe = charger_groupe()

if groupe is None:
    raise ValueError("Impossible de charger le groupe.")

app = NoteMasterApp(root, groupe)

root.mainloop()
