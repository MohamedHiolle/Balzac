#!/usr/bin/python3
# -*-coding: UTF-8 -*-
#********************************************************************
# FileName: Comm.py     
#      
# Date:            13/09/2021
# Company:         RHEA Electronique
# Author           Date                 Comment         Version
# PG               13/09/2021           Original        1.00.00
# ********************************************************************

#*****************************************************************************
#*****************************************************************************
# Section : Fichier Include
#*****************************************************************************
#*****************************************************************************
import os, json, requests, ast
import RPi.GPIO as GPIO
from datetime import datetime
from time import sleep
import serial

# Coupe la Wifi
#os.system('sudo rfkill block wifi')
os.system('sudo rfkill block bluetooth')


#*****************************************************************************
#*****************************************************************************
# initialisation du port série UART
# Baud : 115200
# Bit : 8
# Stop : 1
# Matériel : None
#*****************************************************************************
#*****************************************************************************
def envoi_RS232(envoi, delais, enr):
    global recoit, erreurGSM

    delais = int(delais)/1000
    ser = serial.Serial("/dev/ttyS2", 115200, timeout = delais)
    ser.flush()
    envoi = envoi + '\r'
    print (envoi)
    ser.write(envoi.encode('ascii'))
    recoit = ser.readline().decode("utf8")
    #print (len(recoit))
    recoit = ser.readline().decode("utf8")
    print (recoit)

# Initialise le port POWER_GSM pour alimenter le composant MODEM

GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)

while (1):
    cmd = input("entrer commande AT: ")
    envoi_RS232(cmd, 500, 0)
# Quit le programme
exit()


   
