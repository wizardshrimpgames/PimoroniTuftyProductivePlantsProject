# PimoroniTuftyProductivePlantsProject
Contains the app I made for my Pimoroni Tufty 2350. 
A project that created an app used for productivity which displays a timer at the top to keep track of time, and shows a plant in the middle which needs watering every 15 minutes. 
The plant is watered by using the tilt sensor in the multi sensor stick that comes with the tufty stem kit. I clipped mine to a 3D printed watering can for extra whimsy: https://www.printables.com/model/1962964-watering-can-with-clip-for-sensor-stick

Press the up and down arrows to cycle between different pot styles.
Press the A button to change which plant is displayed.
Press the B button to reset your plant's growth.
Hold the C button to see extra stats like how many times you've watered the plant, and how many plants you've fully grown.

To change how often the plant needs watering change line 23
needs_watering_time = 1000 * 60 * 15
Where this is the time in ms, so the 15 at the end results in 15 minutes, so to change to 30 minutes just change it to 
needs_watering_time = 1000 * 60 * 30

Watch how I made it here:
https://youtu.be/mDbruJEnM4Y
