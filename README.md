# Zenithpad
A macropad with 2 rotary encoders and 6 keys! Runs on KMK firmware.
# Features
3d printed case, with a top and bottom section.
Two EC11 rotary encoders.
6 Keys. 
# CAD Model
Everything fits together using 4 M3 Bolts and heatset inserts. 4 for the case.
![screenshot](assets/CAD.png "CAD")
It is made of 2 separate 3d printable pieces.
Made in Fusion 360.

# PCB
Here is my PCB! It was made in KiCad.  
Schematic:  
![screenshot](assets/Schematic.png "Schematic")
PCB:  
![screenshot](assets/PCB.png "PCB")


# Firmware Overview
This hackpad uses KMK firmware for everything.
The left rotary encoder zooms in and out. The right one increases and decreases volume. Press any to mute. All the other keys are function keys (F13-F18) so I can easily reassign them to another tool later.
To install, upload the KMK firmware package, and then add the main.py file.
# BOM
Here should be everything you need to make this hackpad

* 6x Cherry MX Switches
* 6x DSA Keycaps
* 4x M3x5x4 Heatset inserts
* 4X M3x12mm SHCS Bolts
* 2x EC11 Rotary Encoder
* 1x XIAO RP2040
* 1x Case (2 printed parts)
