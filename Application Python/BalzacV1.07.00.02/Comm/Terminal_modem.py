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
#    print (envoi)
    ser.write(envoi.encode('ascii'))
    recoit = ser.readline()
    print (envoi)
    recoit = ser.readline()
    hex = ' '.join(format(b, '02X') for b in recoit)
#.decode("utf8")
    #print (recoit)
    print (hex)

#*****************************************************************************
#*****************************************************************************
# Initialisation MODEM
#*****************************************************************************
#*****************************************************************************
def Init_MODEM():
# Initialise la liaison GSM
    print ("Attend initialisation MODEM (10s)")
    sleep(10)

    print ("Command AT")
    envoi_RS232("AT", 1000, 0) 
    sleep(0.5)

    print ("Commande ATE1")
    envoi_RS232("ATE1", 1000, 0)
    sleep(0.5)

    print ("Commad ATH")
    envoi_RS232("ATH", 1000, 0)
    sleep(0.5)


    print ("Fin init modem ...")


#*****************************************************************************
#*****************************************************************************
# Init pour une liaison internet:
# fichier /etc/ppp/peers/rnet en mode sudo -i
#	connect "/usr/sbin/chat -v -f /etc/chatscripts/gprs -T {APN}"
#						-> remplacer {APN} par mobiledata (URBANEO)
#	/dev/ttyS2
#	115200
#	noipdefault
#	usepeerdns
#	defaultroute
#	persist
#	noauth
#	nocrtscts
#	local
#
#
# fichier /etc/chatscrips/gprs en mode sudo -i
#	après la commande ATE1, ilfaut les commandes
#	OK		AT+CGSOCKCONT=1,"IP","\T"
#	OK		AT+CSOCKSETPN=1
#	OK		AT+CIPMODE=0
#	OK		AT+CGDCONT=1,"IP","\T","",0,0
#	OK		ATD*99#
#	TIMEOUT		22
#	CONNECT		""
#*****************************************************************************
#*****************************************************************************
def Internet(op):
    envoi_RS232('AT+CGSOCKCONT=1,"IP",""', 500, 0)
    sleep(1)
    envoi_RS232("AT+CSOCKSETPN=0", 500, 0)
    sleep(1)
    envoi_RS232("AT+CIPMODE=0", 500, 0)
    sleep(1)
#    envoi_RS232('AT+CGDCONT=1,"IP","' + op + '","",0,0', 500, 0)
#    sleep(2)
#    envoi_RS232("ATD*99#", 500, 0)
#    sleep(2)


# Initialise le port POWER_GSM pour alimenter le composant MODEM

GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)

print ("Arret power_GSM")
GPIO.setup(24, GPIO.OUT, initial=GPIO.LOW)
sleep(2)
print ("Marche power_GSM")
GPIO.output(24, GPIO.HIGH)
# Initialise le port RESET pour composant MODEM
sleep(2)
print ("Mise à zéro RESET")
GPIO.setup(13, GPIO.OUT, initial=GPIO.LOW)
sleep(2)
print ("Mise à un RESET")
GPIO.setup(13, GPIO.OUT, initial=GPIO.HIGH)
sleep(0.5)

# Initialise le port TURN_GSM pour ON(64ms)/OFF(500ms) composant MODEM
print ("Mise à un Turn GSM")
GPIO.setup(6, GPIO.OUT, initial=GPIO.HIGH)
sleep(0.2)
print ("Mise à zéro Turn GSM")
GPIO.output(6, GPIO.LOW)
print ("Fin init")

while (1):
    cmd = input("entrer commande AT: ")
    envoi_RS232(cmd, 500, 0)
# Quit le programme
exit()


   
