from tkinter import Label, Tk, Frame
import time

app_windows = Tk()
app_windows.title("Dijital Masaüstü Saati")
app_windows.geometry("500x500")
app_windows.resizable(1,1)
app_windows.configure(bg="#1e1e2e")

text_font = ("Boulder",36,'bold')
background = "#1e1e2e"
foreground = "#00f5d4"
border_width = 25
main_frame = Frame(app_windows, bg=background)
main_frame.place(relx=0.5, rely=0.5, anchor="center")

#saat etiketi 
label = Label(main_frame, font=text_font, bg=background, fg=foreground, bd=border_width)
label.pack(padx=10, pady=10)
#tarih etiketi
date_label = Label(main_frame, font=text_font, bg=background, fg="#a6adc8", bd=border_width)
date_label.pack(padx=10, pady=10)


def digital_clock():
    time_live = time.strftime("%H:%M:%S")
    label.config(text=time_live)
    #tarih alanı
    date_info= time.strftime("%d %B %Y")
    date_label.config(text=date_info)
    label.after(200,digital_clock)

digital_clock()

app_windows.mainloop()
