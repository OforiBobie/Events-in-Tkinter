from tkinter import *
from tkinter import messagebox
#setup the tkinter window
window=Tk()
window.title("Messagebox")
window.geometry("300x200")
#function to show the messagebox
def msg():
    messagebox.showwarning("Alert","Stop! virus  found")
#button to trigger the messagebox
btn=Button(window,text="Show Alert",command=msg)
btn.pack(pady=50)
#run app
window.mainloop()