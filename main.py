#notepad editor

#import tkinter module for GUI
import tkinter as tk

from tkinter import filedialog, messagebox

#main window
root=tk.Tk()
root.title("Simple Text Editor")    #window title
root.geometry("800x600")   #size of window

#text  editor area
text=tk.Text(
    root,
    wrap=tk.WORD,
    font=("Helvetica", 12)
    )                #text area with word wrap and font

#make text area fill the entire window
text.pack(expand=True, fill=tk.BOTH)

#main logic

#function 1 to create new file
def new_file():
    text.delete(1.0, tk.END)   #delete all text from text box

#function 2 to open existing text file
def open_file():
    file_path=filedialog.askopenfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )   #open file dialog to select text file

    if file_path:  #check if a file is selected
        with open(file_path, "r") as file:      #open selected file in read mode
            text.delete(1.0, tk.END)           #clear old text from editor
            text.insert(tk.END, file.read())  #insert file content into text editor

#function 3 to save current text to a file
def save_file():
    file_path=filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )   #open save file dialog

    if file_path:  #check if a file is selected
        with open(file_path, "w") as file:  #open selected file in write mode
            file.write(text.get(1.0, tk.END))  #write text content to file

# Create menu bar
menu = tk.Menu(root)

# Attach menu bar to the window
root.config(menu=menu)

# Create File menu
# Dropdown under File which has options like New, Open, Save, Exit
file_menu = tk.Menu(menu)

# Add File menu to menu bar
menu.add_cascade(label="File", menu=file_menu)


# Add New option to File menu
file_menu.add_command(label="New", command=new_file)

# Add Open option to File menu
file_menu.add_command(label="Open", command=open_file)

# Add Save option to File menu
file_menu.add_command(label="Save", command=save_file)

# Add a separator line in menu
file_menu.add_separator()

# Add Exit option to close the application
file_menu.add_command(label="Exit", command=root.quit)

# Create Edit menu
# Dropdown under Edit which has options like Cut, Copy, Paste, Delete
edit_menu = tk.Menu(menu)

# Add Edit menu to menu bar
menu.add_cascade(label="Edit", menu=edit_menu)

# Add options to Edit menu
edit_menu.add_command(label="Cut", command=lambda: text.event_generate("<<Cut>>"))
edit_menu.add_command(label="Copy", command=lambda: text.event_generate("<<Copy>>"))
edit_menu.add_command(label="Paste", command=lambda: text.event_generate("<<Paste>>"))
edit_menu.add_command(label="Delete", command=lambda: text.event_generate("<<Delete>>"))

# Create View menu
# Dropdown under View which has options like Zoom In, Zoom Out
view_menu = tk.Menu(menu)

# Add View menu to menu bar
menu.add_cascade(label="View", menu=view_menu)

# Add options to View menu
view_menu.add_command(label="Zoom In", command=lambda: text.event_generate("<<zoom in>>"))
view_menu.add_command(label="Zoom Out", command=lambda: text.event_generate("<<zoom out>>"))




# -------------------- RUN APPLICATION --------------------

# Run the application continuously
# Starts and keeps the window open


root.mainloop()



