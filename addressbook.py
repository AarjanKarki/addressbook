from tkinter import *

class addressbook_():
    def __init__(self,window):
        self.window=window
        listbox_=Listbox(self.window,width=30,height=12).grid(row=0,column=0, rowspan=10)

        lblname=Label(self.window,text='name').grid(row=0,column=1,sticky='w')
        ntryname=Entry(self.window).grid(row=0,column=2)

        lbladdress=Label(self.window,text='address').grid(row=1,column=1,sticky='w')
        ntryaddress=Entry(self.window).grid(row=1,column=2)

        lbltelno=Label(self.window,text='Tel no').grid(row=2,column=1,sticky='w')
        ntrytelno=Entry(self.window).grid(row=2,column=2)

        lblemail=Label(self.window,text='email').grid(row=3,column=1,sticky='w')
        ntryemail=Entry(self.window).grid(row=3,column=2)

        lbldob=Label(self.window,text='DOB').grid(row=4,column=1,sticky='w')
        ntrydob=Entry(self.window).grid(row=4,column=2)

        btnadd=Button(self.window,text='add record',command=self.addrecord ).grid(row=5,column=2)

        btnedit=Button(self.window,text='edit',command=self.edit ).grid(row=0,column=0)
    def addrecord(self):
        pass

    def edit(self):
        pass

if __name__=='__main__':
    window=Tk()
    app=addressbook_(window)
    window.mainloop()
