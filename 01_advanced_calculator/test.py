from typing import Self
import tkinter as tk
window=tk.tk()
label=tk.label(label(window,text='hello'))
label.pack()
element=tk.label(window,text="hello",bg="black",
fg="white",
font=("arial",20))
element.pack()

class person():
 	def __init__(Self, person):
        Self.person = person

    
label=tk.label(window,text="hello")
label.back()

def change_text(Self):
   pass	
label.config(text='welcome')
button=tk.button(window,text='change',
command=change_text)
button.pack()
top=tk.frame(window,bg='light gray')
top.pack(pady=15)
tk.label(top,text='name',bg='light gray').pack(site='left')
tk.entrytop.pack(site="left")
bottom=tk.frame(window,bg="light gray")
bottom.pack(pady=15)
tk.label(bottom,text="titel",
bg="light gray").pack(site="left")
tk.entry 
bottom.pack(site="left")
window.mainloop()