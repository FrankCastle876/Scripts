from pytube import Playlist
import requests
from bs4 import BeautifulSoup
from tkinter import messagebox
import tkinter as tk
from tkinter import filedialog

yt_playlist = ""

def submit(event=None):  # Accept an optional event argument for key binding
    global yt_playlist
    yt_playlist = entry.get()
    root.destroy()

# Set up window
root = tk.Tk()
root.title("Youtube Playlist")
root.geometry("400x150")

tk.Label(root, text="URL of the Playlist").pack(pady=10)
entry = tk.Entry(root, width=30)
entry.pack(pady=5)
entry.focus()  # Automatically focus the entry field

submit_button = tk.Button(root, text="Submit", command=submit)
submit_button.pack(pady=10)

# Bind Enter/Return key to submit function
root.bind('<Return>', submit)

root.mainloop()

#window explorer
root = tk.Tk()
root.withdraw()

file_path = filedialog.asksaveasfilename(defaultextension=".txt", title="Save to:")

#link to the playlist
play_list = Playlist(yt_playlist) 

#lists of urls and names
video_name = []
video_url = []

#loop to extract URL's 
for link in play_list:
    video_url.append(link)

#index for progress
number_of_videos = len(video_url)
index = 1

#name extraction
for item in video_url:
    print(f"Songs completed {index}/{number_of_videos}")
    index += 1
    r = requests.get(item)
    soup = BeautifulSoup(r.text, features="html.parser") 
    url = soup.find_all(name="title")[0]
    title = str(url)
    title = title.replace("<title>","")
    title = title.replace("</title>","")
    video_name.append(title)


counter = 1
with open(file_path, "w") as file:
    for line in video_name:
        file.write(f"{line}\n")
        counter += 1

final_popup = tk.Tk()
final_popup.withdraw()  # Hide the root window
message = "Playlist was saved to " + file_path
messagebox.showinfo("Done", message) 

# For comaprison use notepad ++. Open both files go to plugins > comapre > compare
# Will not work if list is longer than 100 videos
