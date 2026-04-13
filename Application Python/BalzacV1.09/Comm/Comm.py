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

import socket, threading
from queue import Queue
from collections import deque

message_queue = Queue(maxsize=2000)

# Coupe la Wifi
os.system('sudo rfkill block wifi')
os.system('sudo rfkill block bluetooth')

rep_Parametre = "/home/pi/BalzacV1/Parametre/"

headers = {'User-Agent': 'Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:102.0)'}

#*****************************************************************************
#*****************************************************************************
def Update_Statut(Error, Tempe1, Tempe2, ID_Machine, Version, ChaufForce, Vent, Froid, Chauf):
    try:
        response = requests.get("http://suivi-ledistrib.fr/Connexion/Ecrire.php?table=Statut&data1=" + str(Error) + "&data2=" + str(Tempe1) + "&data3=" + str(Tempe2) + "&data4=" + ID_Machine + "&data5=" + Version + "&data6=0&data7=" + str(ChaufForce) + "&data8=" + str(Vent) + "&data9=" + str(Froid) + "&data10=" + str(Chauf), headers=headers)
        if response.status_code == 200:
            return ("OK")
        else:
            print ("Erreur http: ", response.status_code)
            return None
    except Exception as e:
        print("Erreur lors de la récupération des parametres: ", e)
        return None

#*****************************************************************************
#*****************************************************************************
def Update_Upgrade(ID_Machine):
    try:
        response = requests.get("http://suivi-ledistrib.fr/Connexion/ConfigUpdate.php?table=Statut&data1=" + ID_Machine + "&data2=Upgrade&data3=0", headers=headers)
        if response.status_code == 200:
            return ("OK")
        else:
            print ("Erreur http: ", response.status_code)
            return None
    except Exception as e:
        print("Erreur lors de la récupération des parametres: ", e)
        return None

#*****************************************************************************
#*****************************************************************************
def Update_Reboot(ID_Machine):
    try:
        response = requests.get("http://suivi-ledistrib.fr/Connexion/ConfigUpdate.php?table=Statut&data1=" + ID_Machine + "&data2=Reboot&data3=0", headers=headers)
        if response.status_code == 200:
            return ("OK")
        else:
            print ("Erreur http: ", response.status_code)
            return None
    except Exception as e:
        print("Erreur lors de la récupération des parametres: ", e)
        return None


#*****************************************************************************
#*****************************************************************************
def Insere_Historique(ID_Machine, NuCasier, Prix, Error, Temp):
    try:
        response = requests.get("http://suivi-ledistrib.fr/Connexion/Ecrire.php?table=Historique&data1=" + ID_Machine + "&data2=" + str(NuCasier) + "&data3=" + str(Prix) + "&data4=" + str(Error) + "&data5=" + str(Temp), headers=headers)
        if response.status_code == 200:
            return ("OK")
        else:
            print ("Erreur http: ", response.status_code)
            return None
    except Exception as e:
        print("Erreur lors de la récupération des parametres: ", e)
        return None

#*****************************************************************************
#*****************************************************************************
def Insere_Alerte(ID_Machine, Alerte, Error):
    try:
        response = requests.get("http://suivi-ledistrib.fr/Connexion/Ecrire.php?table=Alerte&data1=" + ID_Machine + "&data2=" + Alerte + "&data3=" + str(Error), headers=headers)
        if response.status_code == 200:
            return ("OK")
        else:
            print ("Erreur http: ", response.status_code)
            return None
    except Exception as e:
        print("Erreur lors de la récupération des parametres: ", e)
        return None

#*****************************************************************************
#*****************************************************************************
def Insere_Evenement(ID_Machine, Description):
    try:
        response = requests.get("http://suivi-ledistrib.fr/Connexion/Ecrire.php?table=Evenement&data1=" + ID_Machine + "&data2=" + Description, headers=headers)
        if response.status_code == 200:
            return ("OK")
        else:
            print ("Erreur http: ", response.status_code)
            return None
    except Exception as e:
        print("Erreur lors de la récupération des parametres: ", e)
        return None

#*****************************************************************************
# Section : Lit le fichier parametre.json (prix, code, statut des casiers)
#*****************************************************************************
#*****************************************************************************
def Lit_SIM():
# Lit le fichier SIM
    with open(rep_Parametre + 'SIM.json','r') as infile:
        Donnees= json.load(infile)
    infile.close()
# Lit statut carte SIM    
    return Donnees.get('SIM')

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
def tcp_serveur():

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind(("127.0.0.1", 5001))
    server.listen(5)

    print ("COMM : écoute TCP sur port 5001")

    while True:
        conn, addr = server.accept()
        threading.Thread(target=handle_client, args=(conn,), daemon=True).start()

def tachefond():
        
    while True:
        msg = message_queue.get()

#envoi du message
        try:
            if not internet_ok():
                message_queue.put(msg)
                print ("Pas internet !!!")
                sleep(5)
                continue
            
            print (msg)
            func = msg.get("func")
            args = msg.get("args", {})
            
            if func == "Update_Statut":
                Update_Statut(**args)
            elif func == "Update_Upgrade":
                Update = Update_Upgrade(**args)
            elif func == "Update_Reboot":
                Update = Update_Reboot(**args)
            elif func == "Insere_Historique":
                Update = Insere_Historique(**args)
            elif func == "Insere_Evenement":
                Update = Insere_Evenement(**args)
            elif func == "Insere_Alerte":
                Update = Insere_Alerte(**args)
            else:
                print ("Fonction inconnue :", func)

        except Exception as e:
                print ("Erreur pendant l'execution de", func, ":", e)
    
        finally:
            message_queue.task_done()
            
    sleep(0.1)

def handle_client(conn):
    with conn:
        buffer  = ""
        while True:
            try:
                data = conn.recv(1024)
                if not data:
                    break
                buffer += data.decode()
                while "\n" in buffer:
                    line, buffer = buffer.split("\n", 1)
                    try:
                        msg = json.loads(line.strip())
                        message_queue.put(msg, block=False)
                    except Exception as e:
                        print ("Message invalide :", line.strip(), e)
            except Exception as e:
                print ("Erreur réception client :", e)
                break
            
def internet_ok(timeout=1):
    try:
        socket.setdefaulttimeout(timeout)
        socket.socket(socket.AF_INET, socket.SOCK_STREAM).connect(("8.8.8.8",53))
        return True
    except Exception:
        return False

    
#*****************************************************************************
#*****************************************************************************
# Section : Affichage de "Neu" le temps du chargement des paramètres
#*****************************************************************************
#*****************************************************************************
# Initialise le port POWER_GSM pour alimenter le composant MODEM

if (Lit_SIM() == 'non'):
    print ("Pas de SIM, Fin...")

else:        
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


threading.Thread(target=tachefond, daemon=True).start()
tcp_serveur()


   
