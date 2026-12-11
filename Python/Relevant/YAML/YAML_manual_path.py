import re
import random
import tkinter as tk
from tkinter import messagebox

yml_path = ""

def submit(event=None):  # Accept an optional event argument for key binding
    global yml_path
    yml_path = entry.get()
    root.destroy()

# Set up window
root = tk.Tk()
root.title("UE CHANGING")
root.geometry("400x150")

tk.Label(root, text="Path to YAML file.\nInput syntax: C:\\Path\\To\\Yaml\\UE_testing_mini-1-21.yml").pack(pady=10)
entry = tk.Entry(root, width=30)
entry.pack(pady=5)
entry.focus()  # Automatically focus the entry field

submit_button = tk.Button(root, text="Change", command=submit)
submit_button.pack(pady=10)

# Bind Enter/Return key to submit function
root.bind('<Return>', submit)

root.mainloop()

#yml_path = str(input("Path to YAML file: "))


old_usernames = []
old_full_names = []
new_full_names = []
new_usernames = []
names_dict = {
    'Name': ['Franc', 'Janez', 'Marko', 'Andrej', 'Ivan', 'Anton', 'Luka', 'Joze', 'Matej', 'Jozef', 'Peter', 'Tomaz', 'Marjan', 'Milan', 'Ales', 'Rok', 'Bojan', 'Robert', 'Branko', 'Bostjan', 'Miha', 'Matjaz', 'Gregor', 'David', 'Jan', 'Dejan', 'Martin', 'Igor', 'Nejc', 'Ziga', 'Boris', 'Stanislav', 'Jure', 'Zan', 'Dusan', 'Uros', 'Blaz', 'Matic', 'Mitja', 'Simon', 'Klemen', 'Jakob', 'Jaka', 'Anze', 'Alojz', 'Primoz', 'Gasper', 'Jernej', 'Aljaz', 'Aleksander', 'Marija', 'Ana', 'Maja', 'Irena', 'Mojca', 'Nina', 'Mateja', 'Natasa', 'Eva', 'Andreja', 'Barbara', 'Petra', 'Sara', 'Anja', 'Jozica', 'Katja', 'Nika', 'Tina', 'Tanja', 'Tatjana', 'Sonja', 'Katarina', 'Vesna', 'Alenka', 'Milena', 'Urska', 'Martina', 'Majda', 'Spela', 'Tjasa', 'Jozefa', 'Ema', 'Lara', 'Darja', 'Anica', 'Helena', 'Ivana', 'Dragica', 'Simona', 'Nada', 'Neza', 'Kristina', 'Zala', 'Suzana', 'Masa', 'Zdenka', 'Danica', 'Lidija', 'Marjeta', 'Sabina'],
    'Surname': ['Novak', 'Horvat', 'Kovacic', 'Krajnc', 'Zupancic', 'Kovac', 'Potocnik', 'Mlakar', 'Vidmar', 'Kos', 'Golob', 'Kralj', 'Turk', 'Bozic', 'Korosec', 'Bizjak', 'Zupan', 'Kotnik', 'Hribar', 'Kavcic', 'Rozman', 'Kastelic', 'Oblak', 'Hocevar', 'Petek', 'Zagar', 'Kolar', 'Kosir', 'Koren', 'Klemencic', 'Zajc', 'Knez', 'Medved', 'Kovacevic', 'Zupanc', 'Petric', 'Pirc', 'Hrovat', 'Krasnik', 'Lah', 'Kuhar', 'Pavlic', 'Ursic', 'Zorko', 'Babic', 'Erjavec', 'Tomazic', 'Petrovic', 'Rupnik', 'Jereb', 'Jerman', 'Sever', 'Hodzic', 'Kranjc', 'Gashi', 'Pusnik', 'Majcen', 'Dolenc', 'Lesjak', 'Breznik', 'Perko', 'Mocnik', 'Vidic', 'Furlan', 'Pecnik', 'Pavlin', 'Logar', 'Ribic', 'Jovanovic', 'Jenko', 'Marolt', 'Janezic', 'Znidarsic', 'Jelen', 'Tomsic', 'Pintar', 'Blatnik', 'Markovic', 'Dolinar', 'Cerar', 'Cerne', 'Macek', 'Hren', 'Mihelic', 'Fras', 'Gregoric', 'Kokalj', 'Zadravec', 'Leban', 'Lesnik', 'Bezjak', 'Rus', 'Ceh', 'Ilic', 'Vidovic', 'Bogataj', 'Nikolic', 'Kobal', 'Jug', 'Popovic']
}
# will extract usernames in format "janez.novak" from the yaml file defined in path
# path is yml_path, will be user input later on
def extract_old_usernames(path):
    with open(path) as f: 
        ue_file = f.read() 
    match = re.findall(r'accountName:\s*(\w+\.\w+)', ue_file, re.IGNORECASE)
#   will match email addresses if needed
#   match = re.findall(r'emailAddress:\s*(\w+\.\w+)', ue_file, re.IGNORECASE)
    for name in match:
        old_usernames.append(name)

# will extract full usernames in format "Janez Novak" from the yaml file. it will also delete "Generated Users" from the list
# path is yml_path, will be user input later on
def extract_full_usernames(path):
    with open(path) as f: 
        ue_file = f.read() 
    match = re.findall(r'fullName:\s*([A-Z][a-z]+\s[A-Z][a-z]+)', ue_file, re.IGNORECASE)
    for name in match:
        old_full_names.append(name)
    # "Generated Users" deletion loop
    while True:
        if "Generated Users" in old_full_names:
            old_full_names.remove("Generated Users")
        else:
             break

# function creates full names in format "Janez Novak"
# function also creates usernames in format "janez.novak"
# database in this case is names_dict and it represents from where it pulls new names 
def create_new_names(database):
    index_range_name = len(database['Name']) -1 
    index_range_surname = len(database['Surname']) -1
    for x in range(len(old_full_names)):
        index_name = random.randint(0, index_range_name)
        index_surname = random.randint(0, index_range_surname)
        name = database['Name'][index_name]
        surname = database['Surname'][index_surname]
        new_full_names.append(name + " " + surname)
        # creates new username
        username = new_usernames.append(f"{name.lower()}.{surname.lower()}")

def modify_yml(old, new):
   with open(yml_path) as f:
     yml_file = f.read()
   
   for x in range(len(old)):
       yml_file = yml_file.replace(old[x], new[x])
   #print(yml_file)
   with open(yml_path, "w") as f:
     f.write(yml_file)

extract_old_usernames(yml_path)
extract_full_usernames(yml_path)
create_new_names(names_dict)
modify_yml(old_usernames, new_usernames)
modify_yml(old_full_names, new_full_names)

final_popup = tk.Tk()
final_popup.withdraw()  # Hide the root window
messagebox.showinfo("Done", "YAML file was changed!")
