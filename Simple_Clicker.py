from tkinter import *
from tkinter.ttk import Combobox
import pyautogui as pg
import threading as thr
import json

STATUS = "Auto Clicker"
IS_CLICK_RUNNING = False
ERROR = None

SETTINGS = {
    'button': 'left',
    'interval': 0.1
}

def update_status():
    global STATUS
    if ERROR: label_status.configure(text=ERROR)
    else: label_status.configure(text=STATUS)
    root.after(10, update_status)

def click(button, _interval):
    global ERROR
    ERROR = None
    if button == 'left':
        pg.click(interval=_interval)
    elif button == 'right':
        pg.rightClick(interval=_interval)
    elif button == 'middle':
        pg.middleClick(interval=_interval)
    else:
        ERROR = 'Error: unknown button'
        return 'err'

def start_click():
    global IS_CLICK_RUNNING, ERROR, STATUS
    ERROR = None
    if IS_CLICK_RUNNING: return
    STATUS = "Click..."
    IS_CLICK_RUNNING = True
    button, interval = SETTINGS['button'], SETTINGS['interval']

    while IS_CLICK_RUNNING:
        try:
            if click(button, interval) == 'err': break
        except Exception as e:
            stop_click()
            ERROR = e
            print(e)
            break

def stop_click():
    global IS_CLICK_RUNNING, STATUS
    if not IS_CLICK_RUNNING: return
    IS_CLICK_RUNNING = False
    STATUS = "Stopping..."

def open_settings():
    global SETTINGS, ERROR
    ERROR = None
    keys = ['left', 'right', 'middle']
    root_settings = Toplevel()
    root_settings.title('Settings')
    root_settings.geometry('300x200')
    root_settings.grab_set()

    lb_mouse = Label(root_settings, text='Button', font=('Comic Sans MS', 10))
    mouse = Combobox(root_settings,
                         values = keys,
                         font = ('Comic Sans MS', 8),
                         width = 5,
                         height = 3
                         )
    mouse.current(keys.index(SETTINGS['button']))

    lb_mouse_interval = Label(root_settings, text='Interval', font=('Comic Sans MS', 10))
    entry_mouse_interval = Entry(root_settings, width=5)
    entry_mouse_interval.insert(0, SETTINGS['interval'])

    def update_settings():
        global SETTINGS
        SETTINGS['button'] = mouse.get()
        interval = entry_mouse_interval.get()
        if interval and interval != '':
            SETTINGS['interval'] = float(entry_mouse_interval.get())
        else:
            SETTINGS['interval'] = 0.0
        close_settings()
    def close_settings():
        global SETTINGS
        root_settings.destroy()
    def save_settings():
        global SETTINGS
        update_settings()
        with open('settings.json', 'w') as file:
            file.write(json.dumps(SETTINGS))
        close_settings()
    def load_settings():
        global SETTINGS, ERROR
        try:
            with open('settings.json', 'r') as file:
                SETTINGS = json.loads(file.read())
        except FileNotFoundError:
            ERROR = 'Error: settings.json not found'
        close_settings()

    btn_update = Button(root_settings, text='Update', font=('Comic Sans MS', 8), width=8, command=update_settings)
    btn_cancel = Button(root_settings, text='Cancel', font=('Comic Sans MS', 8), width=8 , command=close_settings)
    btn_save = Button(root_settings, text='Save', font=('Comic Sans MS', 8), width=8, command=save_settings)
    btn_load = Button(root_settings, text='Load', font=('Comic Sans MS', 8), width=8, command=load_settings)

    lb_mouse.place(x=15 + 50, y=10)
    mouse.place(x=13 + 50, y=30)
    lb_mouse_interval.place(x=300 - 90 - 50, y=10)
    entry_mouse_interval.place(x=300 - 80 - 50, y=30)
    btn_update.place(x=(150 - 8 * 4) // 2, y=160 - 30)
    btn_cancel.place(x=(150 - 8 * 4) * 2 // 1.5, y=160 - 30)
    btn_save.place(x=(150 - 8 * 4) // 2, y=160)
    btn_load.place(x=(150 - 8 * 4) * 2 // 1.5, y=160)


root = Tk()
root.geometry("400x230")
root.title("Simple Clicker")
root.resizable(False, False)

label_status = Label(root, font=("Comic Sans MS", 15))
update_status()

btn_start = Button(root,
                   text = "Start",
                   font = ("Comic Sans MS", 15),
                   width = 8,
                   height = 1,
                   command = lambda: thr.Thread(target=start_click, daemon=True).start()
                   )
btn_stop = Button(root,
                  text = "Stop",
                  font = ("Comic Sans MS", 15),
                  width = 8,
                  height = 1,
                  command = stop_click
                  )
btn_settings = Button(root,
                      text = "Settings",
                      font = ("Comic Sans MS", 15),
                      width = 8,
                      height = 1,
                      command = open_settings
                      )

label_status.pack()
btn_start.place(x=(200-8*7)//2+15, y=50)
btn_stop.place(x=(200-8*7)*1.5-15, y=50)
btn_settings.place(x=(200-8*7), y=100+10)

root.mainloop()