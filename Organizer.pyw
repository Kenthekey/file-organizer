#File Organizer app

#The goal of this project is to take files in a folder 
# and move them to other folders based on the file extension 

# Part 1:
# Take an input of the folder path
# Have Python create a list of files in that path.
# If list does not contains "Music" create the folder.
# If list does not contain "Images" Create the folder.

#Part 2:
# Run through each file in the list and run a check. 
# If list entry ends in .mp3 move to the music folder 
# If the file ends in .png move to the image folder
# When finished output a messege to the user.

# Module to interface with os
import os

# GUI Module
import tkinter
from tkinter import filedialog
from tkinter import messagebox


user_answer = messagebox.askyesno("Organizer","Ready to Organize a folder?")

if user_answer == True:
    folder_path = filedialog.askdirectory()
    
# List of files in path
    file_list = os.listdir(folder_path)

# Creating the folders if they don't exist
    music_folder = fr"{folder_path}\Music"
    image_folder = fr"{folder_path}\Images"

    if "Music" not in file_list:
        os.makedirs(music_folder)
    if "Images" not in file_list:
        os.makedirs(image_folder)

# Moving files
    for file in file_list:
        if ".mp3" in file:
            os.rename(fr"{folder_path}\{file}" , fr"{music_folder}\{file}")
        if ".png" in file:
            os.rename(fr"{folder_path}\{file}" , fr"{image_folder}\{file}")

    messagebox.showinfo("Organizer", "Your Files are Organized! :)")
