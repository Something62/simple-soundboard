import tkinter as tk
from tkinter import ttk
from tkinter import filedialog
from PIL import Image, ImageTk
import pygame


value = 0
mp3_file = ""
filename = ""
fileselected1  = 0
fileselected2  = 0
fileselected3  = 0
fileselected4  = 0
fileselected5  = 0
fileselected6  = 0
fileselected7  = 0
fileselected8  = 0
fileselected9  = 0
file1 = ""
file2 = ""
file3 = ""
file4 = ""
file5 = ""
file6 = ""
file7 = ""
file8 = ""
file9 = ""

def play_music(file):
    pygame.init()
    pygame.mixer.init()
    pygame.mixer.music.load(file)
    pygame.mixer.music.set_volume(value)
    pygame.mixer.music.play()
    sound = pygame.mixer.Sound(file)
    sound.set_volume(value)
    sound.play()

def interface():
    # VARIABLES
    global filename
    global value
    global mp3_file
    global fileselected1, fileselected2, fileselected3, fileselected4, fileselected5, fileselected6, fileselected7, fileselected8, fileselected9

    # FUNCTIONS
    def bind_numpad():
        window.bind('<KeyPress-1>', lambda event: button1())
        window.bind('<KeyPress-2>', lambda event: button2())
        window.bind('<KeyPress-3>', lambda event: button3())
        window.bind('<KeyPress-4>', lambda event: button4())
        window.bind('<KeyPress-5>', lambda event: button5())
        window.bind('<KeyPress-6>', lambda event: button6())
        window.bind('<KeyPress-7>', lambda event: button7())
        window.bind('<KeyPress-8>', lambda event: button8())
        window.bind('<KeyPress-9>', lambda event: button9())
        window.bind('<space>', lambda event: play_button_clicked())
        window.bind('<KeyPress-Shift_L>', lambda event: stop_button())
        window.bind('<KeyPress-Shift_R>', lambda event: stop_button())

        
    def resetboard():
        global fileselected1, fileselected2, fileselected3, fileselected4, fileselected5, fileselected6, fileselected7, fileselected8, fileselected9
        fileselected1 = 0
        fileselected2 = 0
        fileselected3 = 0
        fileselected4 = 0 
        fileselected5 = 0 
        fileselected6 = 0
        fileselected7 = 0
        fileselected8 = 0
        fileselected9 = 0

    def browseFiles():
        global filename
        filename = filedialog.askopenfilename(initialdir = "/",
                                            title = "Select a File",
                                            filetypes = (("MP3 files",
                                                            "*.mp3*"),  # Look specifically for MP3 files
                                                        ("all files",
                                                            "*.*")))

    def button1():
        global mp3_file, fileselected1, filename, file1
        if fileselected1 == 0:
            browseFiles()
            file1 = filename
            fileselected1 += 1
            mp3_file = file1
        else:
            mp3_file = file1

    def button2():
        global mp3_file, fileselected2, filename, file2
        if fileselected2 == 0:
            browseFiles()
            file2 = filename
            fileselected2 += 1
            mp3_file = file2
        else:
            mp3_file = file2

    def button3():
        global mp3_file, fileselected3, filename, file3
        if fileselected3 == 0:
            browseFiles()
            file3 = filename
            fileselected3 += 1
            mp3_file = file3
        else:
            mp3_file = file3

    def button4():
        global mp3_file, fileselected4, filename, file4
        if fileselected4 == 0:
            browseFiles()
            file4 = filename
            fileselected4 += 1
            mp3_file = file4
        else:
            mp3_file = file4

    def button5():
        global mp3_file, fileselected5, filename, file5
        if fileselected5 == 0:
            browseFiles()
            file5 = filename
            fileselected5 += 1
            mp3_file = file5
        else:
            mp3_file = file5

    def button6():
        global mp3_file, fileselected6, filename, file6
        if fileselected6 == 0:
            browseFiles()
            file6 = filename
            fileselected6 += 1
            mp3_file = file6
        else:
            mp3_file = file6

    def button7():
        global mp3_file, fileselected7, filename, file7
        if fileselected7 == 0:
            browseFiles()
            file7 = filename
            fileselected7 += 1
            mp3_file = file7
        else:
            mp3_file = file7

    def button8():
        global mp3_file, fileselected8, filename, file8
        if fileselected8 == 0:
            browseFiles()
            file8 = filename
            fileselected8 += 1
            mp3_file = file8
        else:
            mp3_file = file8

    def button9():
        global mp3_file, fileselected9, filename, file9
        if fileselected9 == 0:
            browseFiles()
            file9 = filename
            fileselected9 += 1
            mp3_file = file9
        else:
            mp3_file = file9


    def on_slider_move(event):
        global value
        value = slider.get()
        vlabel.config(text=f"{int(value)}")

    def play_button_clicked():
        global mp3_file
        play_music(mp3_file)

    def stop_button():
        pygame.mixer.music.stop()
        pygame.mixer.stop()

    # WINDOW SETTINGS    
    window = tk.Tk()
    window.title("soundboard")
    window.attributes('-fullscreen', True)

    bimage = Image.open(r"assets/background.png")
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    bimage = bimage.resize((screen_width, screen_height))
    photo = ImageTk.PhotoImage(bimage)

    background_label = tk.Label(window, image=photo)
    background_label.place(x=0, y=0, relwidth=1, relheight=1)

    # STYLE
    style = ttk.Style()
    style.theme_use('default')
    style.configure("Custom.Horizontal.TScale", sliderbackground="#614a61", troughcolor="#614a61", borderwidth=0)

    custom_style = ttk.Style()
    custom_style.configure("Custom.TButton", background="#5D4153", foreground="white", borderwidth=0, font=("Calibri", 24, "bold"), padding=(10, 60))
    custom_style.map("Custom.TButton",
                     background=[('active', '#5A415A')],
                     foreground=[('active', 'white')])

    sound_button_style = ttk.Style()
    sound_button_style.configure("Sound.TButton", background="#4E4148", foreground="white", borderwidth=0, font=("Calibri", 24, "bold"))
    sound_button_style.map("Sound.TButton",
                           background=[('active', '#614a61')],
                           foreground=[('active', 'white')])
    
    reset_button_style = ttk.Style()
    reset_button_style.configure("Reset.TButton", background="#55414D", foreground="white", borderwidth=0, font=("Calibri", 18, "bold"))
    reset_button_style.map("Reset.TButton", background=[('active', '#5A415A')], foreground=[('active', 'white')])


    # WIDGETS
    vlabel = tk.Label(window, text="0", font=("Calibri", 24, "bold"), background="#59415B", foreground="white")
    vlabel.pack(pady=31, anchor="e", padx=840)

    slider = ttk.Scale(window, from_=0, to=100, orient="horizontal", command=on_slider_move, length=300, style='Custom.Horizontal.TScale')
    slider.pack(pady=0)

    playbutton = ttk.Button(window, text="Play", command=play_button_clicked, style='Custom.TButton')
    playbutton.pack(pady=135, padx=880, anchor="nw")

    stopbutton = ttk.Button(window, text="Stop", command=stop_button, style="Reset.TButton")
    stopbutton.pack()

    resetbutton = ttk.Button(window, text="Reset Soundboard", command=resetboard, style="Reset.TButton")
    resetbutton.pack()

    sound_button_frame = tk.Frame(window, bg="#4E4148", width=300, height=300)
    sound_button_frame.pack(side="bottom", pady=100)

    Button1 = ttk.Button(sound_button_frame, text="Sound 1", command=button1, style="Sound.TButton")
    Button1.grid(row=0, column=0, padx=50, pady=5)

    Button2 = ttk.Button(sound_button_frame, text="Sound 2", command=button2, style="Sound.TButton")
    Button2.grid(row=0, column=1, padx=50, pady=5)

    Button3 = ttk.Button(sound_button_frame, text="Sound 3", command=button3, style="Sound.TButton")
    Button3.grid(row=0, column=2, padx=50, pady=5)

    Button4 = ttk.Button(sound_button_frame, text="Sound 4", command=button4, style="Sound.TButton")
    Button4.grid(row=1, column=0, padx=50, pady=5)

    Button5 = ttk.Button(sound_button_frame, text="Sound 5", command=button5, style="Sound.TButton")
    Button5.grid(row=1, column=1, padx=50, pady=5)

    Button6 = ttk.Button(sound_button_frame, text="Sound 6", command=button6, style="Sound.TButton")
    Button6.grid(row=1, column=2, padx=50, pady=5)

    Button7 = ttk.Button(sound_button_frame, text="Sound 7", command=button7, style="Sound.TButton")
    Button7.grid(row=2, column=0, padx=50, pady=5)

    Button8 = ttk.Button(sound_button_frame, text="Sound 8", command=button8, style="Sound.TButton")
    Button8.grid(row=2, column=1, padx=50, pady=5)

    Button9 = ttk.Button(sound_button_frame, text="Sound 9", command=button9, style="Sound.TButton")
    Button9.grid(row=2, column=2, padx=50, pady=5)

    bind_numpad()

    window.mainloop()

if __name__ == "__main__":
    interface()
