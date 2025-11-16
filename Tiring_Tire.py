from tkinter import *
import tkinter as tk
import cv2
import pygame
from PIL import Image, ImageTk
import math

# -------------------------
# WINDOW 1 - WELCOME SCREEN
# -------------------------

class CloseWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("WELCOME")

        # Load video using OpenCV
        self.cap = cv2.VideoCapture('demo.mp4')

        # Canvas to display video
        self.canvas = tk.Canvas(self.root, width=1000, height=1000)
        self.canvas.pack()

        # Start updating video frames
        self.update_video()

    def update_video(self):
        ret, frame = self.cap.read()

        if ret:
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(frame)
            self.photo = ImageTk.PhotoImage(image=img)

            self.canvas.create_image(0, 0, anchor=tk.NW, image=self.photo)
            self.root.after(5, self.update_video)  # Update every 5ms


# -------------------------
# WINDOW 2 - MAIN CALCULATOR
# -------------------------

def window2():

    def calculate():
        # Getting input values
        tire_diameter = float(tire_diameter_entry.get())
        speedometer_reading = float(speedometer_reading_entry.get())
        diameter_error = float(diameter_error_entry.get())

        # Calculate Time
        time = (1 * 3600) // speedometer_reading  # 1 mile = 3600 sec

        # Total revolutions = Distance / Circumference
        total_revolutions = (1 * 5280 * 12) / (math.pi * tire_diameter)

        # Revolutions per second
        revolutions_per_sec = (speedometer_reading * 5280 * 12) / (3600 * math.pi * tire_diameter)

        # Actual speed considering diameter error
        actual_diameter = tire_diameter * (1 + diameter_error / 100)
        actual_speed = (speedometer_reading * 5280 * 12) / (3600 * math.pi * actual_diameter)

        # Updating Labels
        result_speed_label.config(text=f"Actual speed: {actual_speed:.1f} mph")
        result_time_label.config(text=f"Time: {time:.1f} seconds")
        result_total_revolutions_label.config(text=f"Total Number of Revolutions: {total_revolutions:.1f}")
        result_revolutions_per_second_label.config(text=f"Revolutions per Second: {revolutions_per_sec:.1f}")

    # Creating window
    root = Tk()
    fun.withdraw()
    root.title("Speedometer Calculator")
    lilac = "#C8A2C8"
    root.config(bg=lilac)

    # Labels and Entries
    tire_diameter_label = Label(root, text="Tire diameter (inches):", fg="black", bg=lilac, font=('Arial', 25))
    tire_diameter_entry = Entry(root, fg="blue", bg=lilac, font=('Arial', 25))

    speedometer_reading_label = Label(root, text="Speedometer reading (mph):", fg="black", bg=lilac, font=('Arial', 25))
    speedometer_reading_entry = Entry(root, fg="blue", bg=lilac, font=('Arial', 25))

    diameter_error_label = Label(root, text="Diameter error (%):", fg="black", bg=lilac, font=('Arial', 25))
    diameter_error_entry = Entry(root, fg="blue", bg=lilac, font=('Arial', 25))

    calculate_button = Button(root, text="Calculate", command=calculate, bg='lightblue', font=('Arial', 25))

    result_speed_label = Label(root, text="Actual speed: ", fg="blue", bg=lilac, font=('Arial', 25))
    result_time_label = Label(root, text="Time: ", fg="blue", bg=lilac, font=('Arial', 25))
    result_total_revolutions_label = Label(root, text="Total Number of Revolutions: ", fg="blue", bg=lilac,
                                           font=('Arial', 25))
    result_revolutions_per_second_label = Label(root, text="Revolutions per Second: ", fg="blue", bg=lilac,
                                                font=('Arial', 25))

    # Grid Layout
    tire_diameter_label.grid(row=3, column=0, padx=8, pady=10)
    tire_diameter_entry.grid(row=3, column=1)
    speedometer_reading_label.grid(row=4, column=0, padx=8, pady=10)
    speedometer_reading_entry.grid(row=4, column=1)
    diameter_error_label.grid(row=5, column=0, padx=8, pady=10)
    diameter_error_entry.grid(row=5, column=1)
    calculate_button.grid(row=6, column=0, columnspan=2, pady=10)

    result_speed_label.grid(row=7, column=0, columnspan=2, pady=10)
    result_time_label.grid(row=8, column=0, columnspan=2, pady=10)
    result_total_revolutions_label.grid(row=9, column=0, columnspan=2, pady=10)
    result_revolutions_per_second_label.grid(row=10, column=0, columnspan=2, pady=10)


# -------------------------
# WINDOW 3 - MAIN SCREEN
# -------------------------

fun = tk.Tk()
fun.title('TIRING TIRE')

# Background video on loop
video_capture = cv2.VideoCapture("video.mp4")

def update_frame():
    ret, frame = video_capture.read()

    if ret:
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        frame = cv2.resize(frame, (800, 700))
        photo = ImageTk.PhotoImage(image=Image.fromarray(frame))

        label.config(image=photo)
        label.image = photo

        fun.after(10, update_frame)
    else:
        video_capture.set(cv2.CAP_PROP_POS_FRAMES, 0)
        update_frame()

label = tk.Label(fun)
label.pack()
update_frame()

# Next Button
btn1 = Button(fun, text='NEXT', bg='green', fg='black', height=3, width=13, command=window2)
btn1.place(relx=0.9, rely=0.8, anchor=CENTER)

# Music Play Button
pygame.mixer.init()

def play():
    pygame.mixer.music.load("sound.mp3")
    pygame.mixer.music.play()

b1 = Button(fun, text='PLAY SONG', bg='pink', fg='blue', font=('Arial', 20), command=play)
b1.place(relx=0.1, rely=0.8, anchor=CENTER)

fun.geometry('800x700')
fun.configure(bg='black')
fun.mainloop()
