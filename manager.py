from tkinter import *
from tkinter import ttk
import sys
import os
from login import Login
from login import Registro
from container import Container


class Manager(Tk):
    def __init__(self,*args,**kwargs):
        super().__init__(*args, **kwargs)
        self.title("Mini Market Management System")
        self.geometry("1100x650+120+20")
        self.resizable(False,False)
        container=Frame(self)
        container.pack(side="top",fill="both",expand=True)
        container.configure(bg="#9350f2")
        self.frames = {}
        for i in (Login, Registro,Container):
            frame = i(container,self)
            self.frames[i] = frame
        self.show_frame(Container)
        self.style= ttk.Style()
        self.style.theme_use("clam")
        
    def show_frame(self,container):
        frame = self.frames[container]
        frame.tkraise()
def main():
    app = Manager()
    app.mainloop()

if __name__ == "__main__":
    main()
            
        
        
        
    
