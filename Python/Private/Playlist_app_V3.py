from pytube import Playlist
import requests
from bs4 import BeautifulSoup
import tkinter as tk
from tkinter import filedialog
from tqdm import tqdm
import ctypes 
import re

GetConsoleWindow = ctypes.windll.kernel32.GetConsoleWindow
SetForegroundWindow = ctypes.windll.user32.SetForegroundWindow
hWnd = GetConsoleWindow()
yt_playlist = input("Insert playlist link: ")

#window explorer
root = tk.Tk()
root.withdraw()
root.attributes('-topmost', True)
root.focus_force()
file_path = filedialog.asksaveasfilename(defaultextension=".txt", title="Save to:")

if hWnd:
    SetForegroundWindow(hWnd)

#link to the playlist
play_list = Playlist(yt_playlist) 

#lists of urls and names
video_name = []
video_url = []

# #loop to extract URL's 
# for link in play_list:
#     video_url.append(link)

# #index for progress
# number_of_videos = len(video_url)
# index = 1

# #name extraction
# for item in tqdm(video_url, desc="Exctracting the playlist"):
#     #print(f"Songs completed {index}/{number_of_videos}")
#     #index += 1
#     r = requests.get(item)
#     soup = BeautifulSoup(r.text, features="html.parser") 
#     url = soup.find_all(name="title")[0]
#     title = str(url)
#     title = title.replace("<title>","")
#     title = title.replace("</title>","")
#     title = title.replace("- YouTube","")
#     video_name.append(title)

html = play_list.html

# extract titles
video_name = re.findall(
    r'"lockupMetadataViewModel":\{.*?"title":\{"content":"(.*?)"\}',
    html
)

video_name = [t.encode().decode("unicode_escape") for t in video_name]

print(f"\nFound {len(video_name)} videos\n")

# WRITE with real tqdm progress
with open(file_path, "w", encoding="utf-8") as file:
    for line in tqdm(video_name, desc="Saving playlist", unit="video"):
        file.write(line + "\n")

# write to file (counter counts lines where to write to)
counter = 1
with open(file_path, "w") as file:
    for line in video_name:
        #Will try to write to a file
        try:
            file.write(f"{line}\n")
            counter += 1
        except:
            #if there are special characters, they will be skipped
            line = line.encode('ascii', 'ignore')
            line = line.decode()
            file.write(f"{line}\n")
            counter += 1

# !!!!message box if you want it
# final_popup = tk.Tk()
# final_popup.withdraw()  # Hide the root window
# message = "Playlist was saved to " + file_path
# messagebox.showinfo("Done", message) 
print(f"Done\nSaved to {file_path}\n")
input("Press a key to exit...")
# For comaprison use notepad ++. Open both files go to plugins > comapre > compare
# Will not work if list is longer than 100 videos
