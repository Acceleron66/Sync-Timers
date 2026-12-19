"'from Timer import *'"
from time import *
from tkinter import *
import tkinter.messagebox as box
import tkinter.font as tkFont

window = Tk()
label = Label(window, text = 'Sync Timers')
label.pack(padx = 200, pady = 10)
ver = Label(window, text = 'Ver. 1.5.3')
ver.pack(padx = 200, pady = 10)
window.title('Sync Timers')


custom_font = tkFont.Font(family='Arial', size = 25)
window.configure(bg = 'lightyellow')
label.configure(bg = 'lightyellow', font=custom_font, fg = 'black')

def background():
    if window.cget('bg') == 'lightyellow':
        window.configure(bg = 'darkslategrey')
        label.configure(fg = 'white')
        window.configure(bg = 'darkslategrey')
        label.configure(bg = 'darkslategrey', fg = 'lightyellow')
    else:
        window.configure(bg = 'lightyellow' )
        window.configure(bg = 'lightyellow')
        label.configure(bg = 'lightyellow', fg = 'black')

def setTimer():
    new = Tk()
    new.title('create Timer')
    new.configure(bg = window.cget('bg'))

    name = Frame(new)
    wrd1 = Label(new, text='enter name')
    wrd1.pack(padx = 200, pady = 50)
    wrd1.configure(bg = window.cget('bg'), fg = label.cget('fg'))
    ent1 = Entry(new)
    ent1.pack(padx = 200, pady = 50)

    wrd2 = Label(new, text='hours')
    wrd2.pack(padx = 200, pady = 5)
    wrd2.configure(bg = window.cget('bg'), fg = label.cget('fg'))
    ent2 = Entry(new)
    ent2.pack(padx = 200, pady = 5)

    wrd3 = Label(new, text='Minutes')
    wrd3.pack(padx = 200, pady = 5)
    wrd3.configure(bg = window.cget('bg'), fg = label.cget('fg'))
    ent3 = Entry(new)
    ent3.pack(padx = 200, pady = 5)

    wrd4 = Label(new, text='Seconds')
    wrd4.pack(padx = 200, pady = 5)
    wrd4.configure(bg = window.cget('bg'), fg = label.cget('fg'))
    ent4 = Entry(new)
    ent4.pack(padx = 200, pady = 5)


    class Timer():
        "'A Base Class to Define Timers'"
        count = 0
        def __init__(self, nm, hr, mnt, scnd):
            self.name = nm
            self.hour = hr
            self.minute = mnt
            self.second = scnd
            self.time = str(self.hour) + ':' + str(self.minute) + ':' + str(self.second)
            try:
                if (int(self.second) > 59 or int(self.minute) > 59) or (self.second < 1 and self.minute <1 and self.hour < 1):
                    error = box.showerror('Invalid', 'Invalid Number, please retry')
                    return
                if self.second == 6 and self.minute == 6 and self.hour == 6:
                    warn = box.showwarning('warning', 'Timer has been canceled: it is dangerous and poses a threat to you raspberry pi system')
                    return
                Timer.count += 1
                self.pad = Tk()
                self.pad.title(self.name)
                self.pad.configure(bg = 'white')
                self.show = Label(self.pad, text = '', bg = 'white', fg = 'black')
                self.show.pack(padx=200, pady=50)
            except:
                box.showerror('error', 'Please enter a number value')
        def end(self):
            print('Finshed')
        def pause(self, length):
            sleep(length)
        def on(self):
            if self.second == -1:
                self.minute -= 1
                self.second = 59
                if self.minute == -1:
                    self.hour -= 1
                    self.minute = 59
                    self.second = 59
            self.time = str(self.hour) + ':' + str(self.minute) + ':' + str(self.second)
            self.second -= 1
            self.show.configure(text = self.time)
            self.pause(1)


    def dialog():
        def check():
            try:
                global test
                test = Timer(ent1.get(), int(ent2.get()), int(ent3.get()), int(ent4.get()))
                while test.hour > 0 or test.minute > 0 or test.second > 0:
                    test.on()
                    test.show.configure(text=test.time)
                    test.show.update()
            except:
                box.showerror('error', 'Please enter an integer value')
        check()
        box.showinfo('Timer is up', 'Timer ' + test.name + ' is up.')
    btn_set = Button(new, text='Set Timer', command=dialog)
    btn_set.pack(padx = 200, pady=50)
btn = Button(window, text = 'Set new Timer', command = setTimer)
btn.pack(padx = 200, pady=50)
switch_btn = Button(window, text='colour modes', command = background)
switch_btn.pack(padx = 200, pady = 50)



window.mainloop()
