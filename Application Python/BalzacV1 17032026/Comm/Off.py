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
import os
import RPi.GPIO as GPIO

# Coupe la Wifi
#os.system('sudo rfkill block wifi')
os.system('sudo rfkill block bluetooth')


#*****************************************************************************
#*****************************************************************************
# Section : Affichage de "Neu" le temps du chargement des paramètres
#*****************************************************************************
#*****************************************************************************
GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)

print ("Arret power_GSM")
#os.system('echo 80 | sudo poff rnet')
os.system('echo 80 | sudo poff test')
GPIO.setup(24, GPIO.OUT, initial=GPIO.LOW)
exit()


   

