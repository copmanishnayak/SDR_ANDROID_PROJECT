import tkinter as tk
from tkinter import filedialog, messagebox
import json
import os
import time

from search_engine import search_mobile

CONFIG_FILE = "config.json"


def load_folder():

    if os.path.exists(CONFIG_FILE):

        try:

            with open(CONFIG_FILE, "r") as f:

                data = json.load(f)

                folder_var.set(
                    data.get(
                        "db_folder",
                        "No Folder Selected"
                    )
                )

        except:
            pass


def select_folder():

    folder = filedialog.askdirectory()

    if folder:

        folder_var.set(folder)

        with open(CONFIG_FILE, "w") as f:

            json.dump(
                {"db_folder": folder},
                f,
                indent=4
            )


def copy_result():

    text = result_box.get(
        "1.0",
        tk.END
    )

    if text.strip():

        root.clipboard_clear()
        root.clipboard_append(text)

        messagebox.showinfo(
            "Copy",
            "Result Copied"
        )


def clear_result():

    mobile_var.set("")

    result_box.delete(
        "1.0",
        tk.END
    )

    status_var.set("Ready")

    mobile_entry.focus()


def search_data():

    mobile = mobile_var.get().strip()

    if not mobile.isdigit():

        messagebox.showwarning(
            "Warning",
            "Only Mobile Number Allowed"
        )

        return

    if len(mobile) != 10:

        messagebox.showwarning(
            "Warning",
            "Enter 10 Digit Mobile Number"
        )

        return

    db_folder = folder_var.get()

    if not os.path.exists(db_folder):

        messagebox.showerror(
            "Error",
            "Select Database Folder"
        )

        return

    start = time.time()

    results = search_mobile(
        db_folder,
        mobile
    )

    elapsed = round(
        time.time() - start,
        2
    )

    result_box.delete(
        "1.0",
        tk.END
    )

    if not results:

        result_box.insert(
            tk.END,
            "No Record Found"
        )

        status_var.set(
            f"Records : 0 | Time : {elapsed} sec"
        )

        return

    output = ""

    for r in results:

        output += "\n"

        for key, value in r.items():

            output += (
                f"{key:<25}: {value}\n"
            )

        output += (
            "\n----------------------------------------\n"
        )

    output += (
        f"\nRecords Found : {len(results)}"
    )

    output += (
        f"\nSearch Time   : {elapsed} sec"
    )

    result_box.insert(
        tk.END,
        output
    )

    status_var.set(
        f"Records : {len(results)} | Time : {elapsed} sec"
    )


root = tk.Tk()

root.title("SDR MOBILE SEARCH")
root.geometry("1000x700")

folder_var = tk.StringVar()
mobile_var = tk.StringVar()
status_var = tk.StringVar(value="Ready")

title = tk.Label(
    root,
    text="SDR MOBILE SEARCH",
    font=("Arial", 20, "bold")
)

title.pack(pady=10)

tk.Label(
    root,
    text="Database Folder"
).pack()

tk.Label(
    root,
    textvariable=folder_var,
    fg="blue"
).pack()

tk.Button(
    root,
    text="SELECT FOLDER",
    command=select_folder,
    width=20
).pack(pady=5)

load_folder()

tk.Label(
    root,
    text="Mobile Number"
).pack(pady=10)

mobile_entry = tk.Entry(
    root,
    textvariable=mobile_var,
    width=35,
    font=("Arial", 12)
)

mobile_entry.pack()

mobile_entry.focus()

button_frame = tk.Frame(root)
button_frame.pack(pady=10)

tk.Button(
    button_frame,
    text="SEARCH",
    command=search_data,
    width=15
).pack(side="left", padx=5)

tk.Button(
    button_frame,
    text="COPY",
    command=copy_result,
    width=15
).pack(side="left", padx=5)

tk.Button(
    button_frame,
    text="CLEAR",
    command=clear_result,
    width=15
).pack(side="left", padx=5)

result_frame = tk.Frame(root)

result_frame.pack(
    fill="both",
    expand=True,
    padx=10,
    pady=10
)

scrollbar = tk.Scrollbar(
    result_frame
)

scrollbar.pack(
    side="right",
    fill="y"
)

result_box = tk.Text(
    result_frame,
    wrap="word",
    yscrollcommand=scrollbar.set
)

result_box.pack(
    side="left",
    fill="both",
    expand=True
)

scrollbar.config(
    command=result_box.yview
)

status_label = tk.Label(
    root,
    textvariable=status_var,
    anchor="w"
)

status_label.pack(
    fill="x",
    padx=10,
    pady=5
)

root.bind(
    "<Return>",
    lambda e: search_data()
)

root.mainloop()