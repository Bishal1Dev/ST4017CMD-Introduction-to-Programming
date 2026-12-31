import tkinter as tk

root = tk.Tk()  # Window creation
root.geometry("500x400")
root.title("My Login")

login_frame = tk.Frame(root)

usernameLabel = tk.Label(login_frame, text="Username")
usernameLabel.pack()

usernameEntry = tk.Entry(login_frame)
usernameEntry.pack()

passwordLabel = tk.Label(login_frame, text="Password")
passwordLabel.pack()

passwordEntry = tk.Entry(login_frame, show="*")
passwordEntry.pack()

login_frame.pack()

root.mainloop()
