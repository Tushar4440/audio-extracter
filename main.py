import tkinter as tk
from tkinter import filedialog, messagebox
from utils.extractor import extract_audio, list_audio_streams


# * select/import file for uploading
def select_file():
    file_path = filedialog.askopenfilename(
        title="Select a video file",
        filetypes=[("Video files", "*.mp4 *.mkv *.avi *.mov"), ("All files", "*.*")],
    )
    if file_path:
        entry_file.delete(0, tk.END)
        entry_file.insert(0, file_path)

        #*List audio streams
        streams = list_audio_streams(file_path)
        listbox.delete(0, tk.END)
        for i, s in enumerate(streams):
            listbox.insert(tk.END, f"Track {i}: {s}")


# * extract function
def extract():
    input_file = entry_file.get()
    output_format = format_var.get()
    selected = listbox.curselection()

    if not input_file:
        messagebox.showerror("Error", "Please select a file first!")
        return
    if not selected:
        messagebox.showerror("Error", "Please select an audio track!")
        return

    try:
        stream_index = selected[0]
        result = extract_audio(input_file, stream_index, output_format)
        messagebox.showinfo("Success", f"Audio saved at: {result}")
    except Exception as e:
        messagebox.showerror("Error", str(e))


# GUI Window

root = tk.Tk()
root.title("Audio Extractor")
root.geometry("600x400")

# File Selection

tk.Label(root, text="Select Video File").pack(pady=5)
entry_file = tk.Entry(root, width=40)
entry_file.pack(pady=5)
tk.Button(root, text="Browse", command=select_file).pack(pady=5)

# Audio Track Selection

tk.Label(root, text="Available Audio Tracks:").pack(pady=5)
listbox = tk.Listbox(root, width=60, height=5)
listbox.pack(pady=5)

# Format Selection

tk.Label(root, text="Choose Output Format: ").pack(pady=5)
format_var = tk.StringVar(value="mp3")
formats = ["mp3", "wav", "aac", "flac", "ogg", "m4a"]
tk.OptionMenu(root, format_var, *formats).pack(pady=5)

# Extract button
tk.Button(root, text="Extract Audio", command=extract).pack(pady=10)
root.mainloop()
