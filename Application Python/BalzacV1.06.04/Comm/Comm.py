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
import os, requests, ast
import RPi.GPIO as GPIO
from datetime import datetime
from time import sleep
import serial, json

# Coupe la Wifi
os.system('sudo rfkill block wifi')
os.system('sudo rfkill block bluetooth')

rep_Parametre = "/home/pi/BalzacV1/Parametre/"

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
    global recoit

    try:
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
        if (recoit[:5] == "ERROR"):
            print ("Défaut opérateur")
            sleep(10)
    except:
        recoit = ""
        print ("ERREUR UART...")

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

    print ("Commande ATH")
    envoi_RS232("ATH", 1000, 0)
    sleep(0.5)

    print ("Commande AT+CREG (enregistrement du réseau: 0,1 ou 0,5)")
    envoi_RS232("AT+CREG?", 1000, 0)
    sleep(0.5)

    print ("Commande AT+CGATT (attachement au réseau: 1)")
    envoi_RS232("AT+CGATT?", 1000, 0)
    sleep(0.5)

 # verifie si operateur
    for i in range (0, 10):
        envoi_RS232("AT+COPS?", 1000, 0)
        if len(recoit) == 10:
            sleep(5)
        else:
            break
    operateur = recoit

    print ("Commande AT+CSQ")
    envoi_RS232("AT+CSQ", 1000, 0)
    sleep(0.5)

    rssi = recoit
    
    print ("Fin init modem ...")

# Crée le dictionnaire
    Donnees = {}
    Donnees["Operateur"] = operateur[:-2]
    Donnees["RSSI"] = rssi[:-2]
# Ecrit le fichier reseau
    with open (rep_Parametre + 'reseau.json', 'w') as outfile:
        json.dump(Donnees, outfile, indent=4)
    outfile.close()
    

#*****************************************************************************
#*****************************************************************************
def Internet(op):
    envoi_RS232('AT+CGDCONT=1,"IP","' + op + '"', 500, 0)
    sleep(2)
    envoi_RS232("ATD*99#", 500, 0)
    sleep(2)

#*****************************************************************************
#*****************************************************************************
# Section : Affichage de "Neu" le temps du chargement des paramètres
#*****************************************************************************
#*****************************************************************************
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

os.system('echo 80 | sudo poff test')
sleep(2)

Init_MODEM()
Internet("iotde.telefonica.com")
sleep(2)
os.system('sudo pon test')
sleep(80)
os.system('sudo systemctl restart dnsmasq')
sleep(1)
os.system('sudo systemctl enable dnsmasq')
sleep(1)

print ("Fin...")

# Quit le programme
exit()


   
