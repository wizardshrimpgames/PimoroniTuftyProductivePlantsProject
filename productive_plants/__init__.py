import sys
import os
import math
import time
from machine import I2C
from lsm6ds3 import LSM6DS3, NORMAL_MODE_104HZ

sys.path.insert(0, "/system/apps/Productive Plants")
os.chdir("/system/apps/productive_plants")

CX = screen.width / 2
CY = screen.height / 2

screen.antialias = screen.X2

gyro = LSM6DS3(I2C(), mode=NORMAL_MODE_104HZ)
last_time = time.ticks_ms()
last_water_time = time.ticks_ms()
read_interval = 200
#can only water once every 2s
water_interval = 2000
#needs watering every 15m
needs_watering_time = 1000 * 60 * 15

needs_watering = False
ax = 0
ay = 0
az = 0
gx = 0
gy = 0
gz = 0

# details to be shown on the card
plant1_frame_1 = image.load("plant1_frame_1.png")
plant1_frame_2 = image.load("plant1_frame_2.png")
plant1_frame_3 = image.load("plant1_frame_3.png")
plant1_frame_4 = image.load("plant1_frame_4.png")
plant1_frame_5 = image.load("plant1_frame_5.png")
plant1_frame_6 = image.load("plant1_frame_6.png")
plant1_frame_7 = image.load("plant1_frame_7.png")
plant1_frame_8 = image.load("plant1_frame_8.png")
plant1_frame_9 = image.load("plant1_frame_9.png")
plant1_frame_10 = image.load("plant1_frame_10.png")

plant2_frame_1 = image.load("plant2_frame_1.png")
plant2_frame_2 = image.load("plant2_frame_2.png")
plant2_frame_3 = image.load("plant2_frame_3.png")
plant2_frame_4 = image.load("plant2_frame_4.png")
plant2_frame_5 = image.load("plant2_frame_5.png")
plant2_frame_6 = image.load("plant2_frame_6.png")
plant2_frame_7 = image.load("plant2_frame_7.png")
plant2_frame_8 = image.load("plant2_frame_8.png")
plant2_frame_9 = image.load("plant2_frame_9.png")
plant2_frame_10 = image.load("plant2_frame_10.png")

plant3_frame_1 = image.load("plant3_frame_1.png")
plant3_frame_2 = image.load("plant3_frame_2.png")
plant3_frame_3 = image.load("plant3_frame_3.png")
plant3_frame_4 = image.load("plant3_frame_4.png")
plant3_frame_5 = image.load("plant3_frame_5.png")
plant3_frame_6 = image.load("plant3_frame_6.png")
plant3_frame_7 = image.load("plant3_frame_7.png")
plant3_frame_8 = image.load("plant3_frame_8.png")
plant3_frame_9 = image.load("plant3_frame_9.png")
plant3_frame_10 = image.load("plant3_frame_10.png")

plant4_frame_1 = image.load("plant4_frame_1.png")
plant4_frame_2 = image.load("plant4_frame_2.png")
plant4_frame_3 = image.load("plant4_frame_3.png")
plant4_frame_4 = image.load("plant4_frame_4.png")
plant4_frame_5 = image.load("plant4_frame_5.png")
plant4_frame_6 = image.load("plant4_frame_6.png")
plant4_frame_7 = image.load("plant4_frame_7.png")
plant4_frame_8 = image.load("plant4_frame_8.png")
plant4_frame_9 = image.load("plant4_frame_9.png")
plant4_frame_10 = image.load("plant4_frame_10.png")

plant5_frame_1 = image.load("plant5_frame_1.png")
plant5_frame_2 = image.load("plant5_frame_2.png")
plant5_frame_3 = image.load("plant5_frame_3.png")
plant5_frame_4 = image.load("plant5_frame_4.png")
plant5_frame_5 = image.load("plant5_frame_5.png")
plant5_frame_6 = image.load("plant5_frame_6.png")
plant5_frame_7 = image.load("plant5_frame_7.png")
plant5_frame_8 = image.load("plant5_frame_8.png")
plant5_frame_9 = image.load("plant5_frame_9.png")
plant5_frame_10 = image.load("plant5_frame_10.png")

water_icon = image.load("WaterIcon.png")
pot_1 = image.load("Pot1.png")
pot_2 = image.load("Pot2.png")
pot_3 = image.load("Pot3.png")
pot_4 = image.load("Pot4.png")
pot_5 = image.load("Pot5.png")
pot_6 = image.load("Pot6.png")
pot_7 = image.load("Pot7.png")
pot_8 = image.load("Pot8.png")
pot_9 = image.load("Pot9.png")
pot_10 = image.load("Pot10.png")
pot_11 = image.load("Pot11.png")
pot_12 = image.load("Pot12.png")
water_frame_1 = image.load("water_frame_1.png")
water_frame_2 = image.load("water_frame_2.png")
water_frame_3 = image.load("water_frame_3.png")
water_frame_4 = image.load("water_frame_4.png")
water_frame_5 = image.load("water_frame_5.png")
water_frame_6 = image.load("water_frame_6.png")
water_frames = [water_frame_1, water_frame_2,water_frame_3,water_frame_4,water_frame_5,water_frame_6]
current_water_frame = 1
watering = False
animation_interval = 250
last_water_frame_time = time.ticks_ms() 

all_plant_frames1 = [plant1_frame_1, plant1_frame_2, plant1_frame_3, plant1_frame_4, plant1_frame_5, plant1_frame_6, plant1_frame_7, plant1_frame_8, plant1_frame_9, plant1_frame_10]
all_plant_frames2 = [plant2_frame_1, plant2_frame_2, plant2_frame_3, plant2_frame_4, plant2_frame_5, plant2_frame_6, plant2_frame_7, plant2_frame_8, plant2_frame_9, plant2_frame_10]
all_plant_frames3 = [plant3_frame_1, plant3_frame_2, plant3_frame_3, plant3_frame_4, plant3_frame_5, plant3_frame_6, plant3_frame_7, plant3_frame_8, plant3_frame_9, plant3_frame_10]
all_plant_frames4 = [plant4_frame_1, plant4_frame_2, plant4_frame_3, plant4_frame_4, plant4_frame_5, plant4_frame_6, plant4_frame_7, plant4_frame_8, plant4_frame_9, plant4_frame_10]
all_plant_frames5 = [plant5_frame_1, plant5_frame_2, plant5_frame_3, plant5_frame_4, plant5_frame_5, plant5_frame_6, plant5_frame_7, plant5_frame_8, plant5_frame_9, plant5_frame_10]
all_plant_frames = [all_plant_frames1, all_plant_frames2, all_plant_frames3, all_plant_frames4, all_plant_frames5]

all_pots = [pot_1, pot_2, pot_3, pot_4, pot_5, pot_6, pot_7, pot_8, pot_9, pot_10, pot_11, pot_12]
selected_pot = 1
current_plant_frame = 1

current_plant = 1

last_second_time = time.ticks_ms()
total_seconds = 0

times_watered = 0
plants_grown = 0

conffeti_frame_1 = image.load("conffeti_frame_1.png")
conffeti_frame_2 = image.load("conffeti_frame_2.png")
conffeti_frame_3 = image.load("conffeti_frame_3.png")
conffeti_frame_4 = image.load("conffeti_frame_4.png")
conffeti_frame_5 = image.load("conffeti_frame_5.png")
conffeti_frame_6 = image.load("conffeti_frame_6.png")
conffeti_frames = [conffeti_frame_1,conffeti_frame_2,conffeti_frame_3,conffeti_frame_4,conffeti_frame_5,conffeti_frame_6]
last_conffeti_frame = time.ticks_ms()
current_conffeti_frame = 1
showing_conffeti = False

def init():
    pass

def update():
    global all_plant_frames1,all_plant_frames2,all_plant_frames3,all_plant_frames4,all_plant_frames5
    global current_plant, current_plant_frame
    global all_pots, selected_pot
    global water_frames, current_water_frame
    global total_seconds, last_second_time
    global times_watered, plants_grown
    global showing_conffeti,current_conffeti_frame,last_conffeti_frame,conffeti_frames
    global animation_interval,last_water_frame_time,watering,needs_watering,last_water_time,last_time,water_interval
    global read_interval,ax,ay,az,gx,gy,gz
    
    current_time = time.ticks_ms()
    
    # clear the screen
    background = color.oklch(0, 0, 0)
    screen.pen = background
    screen.clear()
    
    screen.pen = color.white
    last_ay = ay
    
    if time.ticks_diff(current_time, last_water_time) >= needs_watering_time:
        needs_watering = True
    
    if time.ticks_diff(current_time, last_time) >= read_interval:
        ax, ay, az, gx, gy, gz = gyro.get_readings()
        last_time = current_time
        
    if ay < 10000 and last_ay > 10000:
        if time.ticks_diff(current_time, last_water_time) >= water_interval:
            last_water_time = current_time
            needs_watering = False
            watering = True
            times_watered = times_watered + 1
            if current_plant_frame < 10:
                current_plant_frame = current_plant_frame + 1
            if current_plant_frame == 10:
                showing_conffeti = True
                plants_grown = plants_grown + 1
                
    if badge.pressed(BUTTON_A):
        if current_plant < 5:
            current_plant = current_plant + 1
        else:
            current_plant = 1
        
    if badge.pressed(BUTTON_B):
        current_plant_frame = 1
        
    if badge.pressed(BUTTON_UP):
        if selected_pot < 12:
            selected_pot = selected_pot + 1
    if badge.pressed(BUTTON_DOWN):
        if selected_pot > 1:
            selected_pot = selected_pot - 1
    
    # draw the pot first
    pot_to_draw = all_pots[selected_pot - 1]
    screen.blit(pot_to_draw, vec2(CX - pot_to_draw.width / 2, CY - pot_to_draw.height / 2 + 25))
    
    all_plant_frames_to_draw = all_plant_frames[current_plant - 1]
    frame_to_draw = all_plant_frames_to_draw[current_plant_frame - 1]
    x_offset, y_offset = get_offset(current_plant)
    # draw the first plant sprite
    screen.blit(frame_to_draw, vec2(CX - frame_to_draw.width / 2 + x_offset, CY - frame_to_draw.height / 2 + y_offset))
    
    #show icon when we need watering
    if needs_watering:
        screen.blit(water_icon, vec2(CX - water_icon.width / 2, CY - water_icon.height / 2 - 20))
    
    if watering:
        water_frame_to_draw = water_frames[current_water_frame - 1]
        screen.blit(water_frame_to_draw, vec2(CX - water_frame_to_draw.width / 2, 0))
        if time.ticks_diff(current_time, last_water_frame_time) >= animation_interval:
            if current_water_frame < 6:
                current_water_frame = current_water_frame + 1
            else:
                current_water_frame = 1
                watering = False
            last_water_frame_time = current_time
    if showing_conffeti:
        conffeti_frame_to_draw = conffeti_frames[current_conffeti_frame - 1]
        screen.blit(conffeti_frame_to_draw, vec2(CX - conffeti_frame_to_draw.width / 2, 0))
        if time.ticks_diff(current_time, last_conffeti_frame) >= animation_interval:
            if current_conffeti_frame < 6:
                current_conffeti_frame = current_conffeti_frame + 1
            else:
                current_conffeti_frame = 1
                showing_conffeti = False
            last_conffeti_frame = current_time
            
    #its been a second, add a second to our timer and display
    if time.ticks_diff(current_time, last_second_time) >= 1000:
        total_seconds = total_seconds + 1
        last_second_time = current_time
    screen.pen = color.white
    
    productive_text = "Productive Time: "
    w1, _ = screen.measure_text(productive_text)
    screen.text(productive_text, (screen.width / 2) - (w1 / 2), 0)
    
    timer_text = get_friendly_time(total_seconds)
    w2, _ = screen.measure_text(timer_text)
    screen.text(timer_text, (screen.width / 2) - (w2 / 2), 10)
    
    if badge.held(BUTTON_C):
        watered_times_text = "Watered " + str(times_watered) + " times."
        w3, _ = screen.measure_text(watered_times_text)
        screen.text(watered_times_text, (screen.width / 2) - (w3 / 2), 30)
        
        plants_grown_text = "Plants grown: " + str(plants_grown)
        w4, _ = screen.measure_text(plants_grown_text)
        screen.text(plants_grown_text, (screen.width / 2) - (w4 / 2), 50)

def get_friendly_time(sec):
    sec = sec % (24 * 3600)
    hour = sec // 3600
    sec %= 3600
    minutes = sec // 60
    sec %= 60
    return "%02d:%02d:%02d" % (hour, minutes, sec)

def get_offset(curr_plant):
    if curr_plant == 1:
        return (0, -2)
    if curr_plant == 2:
        return (-2, -7)
    if curr_plant == 3:
        return (0, 5)
    if curr_plant == 4:
        return (2, 10)
    if curr_plant == 5:
        return (0, -5)

def on_exit():
    pass


run(update)
