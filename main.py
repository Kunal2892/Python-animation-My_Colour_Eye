#importing tkinter
import tkinter as tk

#creating the main window
window=tk.Tk()

# setting the window tittle 

window.title("My Colour Eye")

#setting the window dimension

window.geometry("800x600")

#setting thw backgroun colour of window 

window.configure(bg="#101018")

#adding canvas 

canvas=tk.Canvas(
    window,
    width=800,
    height=600,
    bg="#101018",
    highlightthickness=0
)
canvas.pack()
#outter circle
canvas.create_oval(
    275,175,
    525,425,
    fill="white",
    outline="white"
    )
#middle
canvas.create_oval(
    325,225,
    475,375,
    fill="blue",
    outline="white"
    )  
#inner      
canvas.create_oval(
    370,270,
    425,325,
    fill="black",
    outline="white"
    )    


#making the window running

window.mainloop()

