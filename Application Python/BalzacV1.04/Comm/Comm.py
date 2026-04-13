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
            erreurGSM += 1
            print ("Défaut opérateur")
            sleep(10)
            if erreurGSM > 1:
                print ("!!!!!!!!!! Pas d'opérateur !!!!!!!!!!")
                #fichier = open("/home/pi/BalzacV1/Comm/Operateur.txt", "w")
                #fichier.write("0\n")
                #fichier.close()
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

    print ("Fin init modem ...")


#*****************************************************************************
#*****************************************************************************
def Internet(op):
    envoi_RS232('AT+CGDCONT=1,"IP","' + op + '"', 500, 0)
    sleep(2)
    envoi_RS232("ATD*99#", 500, 0)
    sleep(2)

#*****************************************************************************
#*****************************************************************************
# Section : Lit et efface le fichier base en Json est place dans les variables
#*****************************************************************************
#*****************************************************************************
def EcritureBaseNonLue():
    global erreurBase, Run
# vérifie la taille du fichier
    stats = os.stat("/home/pi/Urbaneo/EcritureBaseCopy.txt")
    if (stats.st_size != 0):
        fichier = open("/home/pi/Urbaneo/EcritureBaseCopy.txt", "r")
        vTable = ""
        vLecture = fichier.readline()
        vTable = str(vLecture)[:len(vLecture)-1]
        if (vTable == "parametre"):
            erreur = 0
            vLecture = fichier.readline()
            vChamps  = str(vLecture)[:len(vLecture)-1]
            NbChamps = int(fichier.readline())
            NbChamps = 1
            vLecture = fichier.readline()
            vDonnees = (str(vLecture)[:len(vLecture)-1],)

        elif (vTable == "maintenance"):
            erreur = 0
            vLecture = fichier.readline()
            vChamps  = str(vLecture)[:len(vLecture)-1]
            NbChamps = int(fichier.readline())
            NbChamps = 7
# date
            vLecture = fichier.readline()
            vDonnees = (str(vLecture)[:len(vLecture)-1],)[:10]
# heure
            vLecture = fichier.readline()
            vDonnees += (str(vLecture)[:len(vLecture)-1],)[:8]
# operateur
            vLecture = fichier.readline()
            vDonnees += (str(vLecture)[:len(vLecture)-1],)[:25]
# type
            vLecture = fichier.readline()
            vDonnees += (str(vLecture)[:len(vLecture)-1],)[:25]
# piece parametre
            vLecture = fichier.readline()
            vDonnees += (str(vLecture)[:len(vLecture)-1],)[:25]
# description
            vLecture = fichier.readline()
            vDonnees += (str(vLecture)[:len(vLecture)-1],)[:100]
# ID
            vLecture = fichier.readline()
            vDonnees += (str(vLecture)[:len(vLecture)-1],)[:10]

        elif (vTable == "historique"):
            erreur = 0
            vLecture = fichier.readline()
            vChamps  = str(vLecture)[:len(vLecture)-1]
            NbChamps = int(fichier.readline())
            NbChamps = 4
# date
            vLecture = fichier.readline()
            vDonnees = (str(vLecture)[:len(vLecture)-1],)[:10]
# heure
            vLecture = fichier.readline()
            vDonnees += (str(vLecture)[:len(vLecture)-1],)[:8]
# destination
            vLecture = fichier.readline()
            vDonnees += (str(vLecture)[:len(vLecture)-1],)[:25]
# ID
            vLecture = fichier.readline()
            vDonnees += (str(vLecture)[:len(vLecture)-1],)[:10]

        else:
            print ("!!!!!!!!! Fichier corrompu -> traitement du fichier !!!!!!!!!!")
            erreur = 1
            while erreur == 1:
                vLecture = fichier.readline()
                vTable = str(vLecture)[:len(vLecture)-1]
                if (vTable == "parametre") or (vTable == "maintenance") or (vTable == "historique"):
                    erreur = 2
       
# Lit les autres lignes    
        lines = fichier.readlines()
        fichier.close()

        if erreur == 0:
            if NbChamps > 1:
                vComm = "INSERT INTO " + vTable + " " + vChamps + " VALUES (" + ("%s," * (NbChamps-1)) + "%s)"
                Donnees = vDonnees
            else:
                vWhere = "(NbLigne = " + str(vDonnees[0]) + ")"
                #vChamps = "MiseAjour='0'"
                vComm = "UPDATE " + vTable + " SET " + vChamps + " WHERE " + vWhere
                Donnees = []
  
            try:
                print (vComm)
                print (Donnees)
                data = {"Comm":(vComm),"Data":(Donnees)}
                vURL = "http://" + Serveur + ":" + HTTPport + "/Http_Ecrire_V1_1.py"
                Recep_Data = requests.get(vURL, params=data)
                if Recep_Data.status_code == 200:
                    fichier = open("/home/pi/Urbaneo/EcritureBaseCopy.txt", "w")
                    for line in lines:
                        fichier.write(line)
                    fichier.close()

            except IOError:
                Recep_Data = "Error Data Base"
                erreurBase += 1
                if erreurBase > 1:
                    print ("!!!!!!!!!! Base indisponible !!!!!!!!!!")
                    fichier = open("/home/pi/Urbaneo/Dbase.txt", "w")
                    fichier.write("0\n")
                    fichier.close()
                    pass
            print (Recep_Data)
            print ("Fin ecriture...")
            print ("")
            sleep(4)
        elif erreur == 2:
            fichier = open("/home/pi/Urbaneo/EcritureBaseCopy.txt", "w")
            fichier.write(vLecture)
            for line in lines:
                fichier.write(line)
            fichier.close()
         
            
#*****************************************************************************
#*****************************************************************************
# Section : Lit et efface le fichier base en Json est place dans les variables
#*****************************************************************************
#*****************************************************************************
def LectureBaseNonLue():
# vérifie la taille du fichier
    stats = os.stat("/home/pi/Urbaneo/LectureBase.txt")
    if (stats.st_size != 0):
        fichier = open("/home/pi/Urbaneo/LectureBase.txt", "r")

        vTable = ""
        vLecture = fichier.readline()
        vTable = str(vLecture)[:len(vLecture)-1]
        fichier.close()

        if vTable != "":
            try:
                print ("Lit la table parametre...")
                data = {"Comm":("SELECT * FROM parametre WHERE ID_Panneau = %s"), "Data":(vTable)}
                print (data)
                vURL = "http://" + Serveur + ":" + HTTPport + "/Http_Lire_V1_1.py"
                Recep_Data = requests.get(vURL, params=data)
                print ("Rec : ",Recep_Data.text)
                if Recep_Data.status_code == 200:
                    Table_Data = ast.literal_eval(Recep_Data.text)
                else:
                    Table_Data = "[]"
# Efface la demamde si réponse de la base 
                fichier = open("/home/pi/Urbaneo/LectureBase.txt", "w")
                fichier.close()
# Enregistre le résultat dans un fichier
                fichier = open("/home/pi/Urbaneo/ParametreBase.txt", "w")
                fichier.write(str(Table_Data) +  "\n")
                fichier.close()
            except IOError:
                Recep_Data = "Error Data Base"
                fichier = open("/home/pi/Urbaneo/Dbase.txt", "w")
                fichier.write("0\n")
                fichier.close()
                pass
            print (Recep_Data)
            print ("Fin lecture parametre...")
            print ("")
            sleep(2)
        
            
#*****************************************************************************
#*****************************************************************************
# Section : Lit un fichier Contacts en Json est place dans les variables
#*****************************************************************************
#*****************************************************************************
def HTTP_Json():
    with open("/home/pi/BalzacV1/Comm/HTTP.json","r") as infile:
        Donnees = json.load(infile)
    infile.close ()
# Initialise la connexion internet
    PIN = Donnees.get("CodePin")
    HTTPport = Donnees.get("HTTPport")
    Serveur = Donnees.get("Serveur")
    print ("IP Serveur : ", Serveur)
    return PIN,HTTPport,Serveur

#*****************************************************************************
#*****************************************************************************
# Section : Affichage de "Neu" le temps du chargement des paramètres
#*****************************************************************************
#*****************************************************************************
PIN,HTTPport,Serveur = HTTP_Json()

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

Run = 1
erreurGSM = 0
erreurBase = 0
os.system('echo 80 | sudo poff test')
sleep(2)

Init_MODEM()
#Internet("mobiledata")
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


   
