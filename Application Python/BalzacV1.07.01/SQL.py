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
import os, json, requests, ast, shutil, socket
import RPi.GPIO as GPIO
from datetime import datetime
from time import sleep

headers = {'User-Agent': 'Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:102.0)'}

#*****************************************************************************
#*****************************************************************************
def send_to_comm(obj):
    try:
        #print (obj)
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.2)
        s.connect(("127.0.0.1", 5001))
        s.send((json.dumps(obj) + "\n").encode())
        s.close()
    except Exception as e:
        print ("Erreur envoi COMM :", e)
        
#*****************************************************************************
#*****************************************************************************
def Date_info():
    try:
        if not internet_ok():
            print ("Pas internet !!!")
            return None
        response = requests.get("http://suivi-ledistrib.fr/Connexion/Date.php", headers=headers)
        if response.status_code == 200:
            #print ("Statut: ",response.text)
            return response.text
        else:
            print ("Erreur http: ", response.status_code)
            return None
    except Exception as e:
        print("Erreur lors de la récupération de la date: ", e)
        return None

#*****************************************************************************
#*****************************************************************************
def Statut_info(ID_Machine):
    try:
        if not internet_ok():
            print ("Pas internet !!!")
            return None
        response = requests.get("http://suivi-ledistrib.fr/Connexion/Lire.php?table=Statut&champ=ID_Machine&data=" + ID_Machine, headers=headers)
        if response.status_code == 200:
            #print ("Statut: ",response.text)
            return response.text
        else:
            print ("Erreur http: ", response.status_code)
            return None
    except Exception as e:
        print("Erreur lors de la récupération du statut: ", e)
        return None

#*****************************************************************************
#*****************************************************************************
def Update_parametre(ID_Machine):
    try:
        if not internet_ok():
            print ("Pas internet !!!")
            return None
        response = requests.get("http://suivi-ledistrib.fr/Connexion/Lire.php?table=Parametre&champ=ID_Machine&data=" + ID_Machine, headers=headers)
        if response.status_code == 200:
# Cherche les parametres
            rep = response.text
            vData = [tData.strip() for tData in rep.split(';') if tData.strip()]
            return (vData)
        else:
            print ("Erreur http: ", response.status_code)
            return None
    except Exception as e:
        print("Erreur lors de la récupération des parametre: ", e)
        return None

#*****************************************************************************
#*****************************************************************************
def Update_Statut(Error, Tempe1, Tempe2, ID_Machine, Version, ChaufForce, Vent, Froid, Chauf):
    send_to_comm({
        "func":"Update_Statut",
        "args": {
            "Error": Error,
            "Tempe1": Tempe1,
            "Tempe2": Tempe2,
            "ID_Machine": ID_Machine,
            "Version": Version,
            "ChaufForce": ChaufForce,
            "Vent": Vent,
            "Froid": Froid,
            "Chauf": Chauf
            }
        })
    
##    try:
##        response = requests.get("http://suivi-ledistrib.fr/Connexion/Ecrire.php?table=Statut&data1=" + str(Error) + "&data2=" + str(Tempe1) + "&data3=" + str(Tempe2) + "&data4=" + ID_Machine + "&data5=" + Version + "&data6=0&data7=" + str(ChaufForce) + "&data8=" + str(Vent) + "&data9=" + str(Froid) + "&data10=" + str(Chauf), headers=headers)
##        if response.status_code == 200:
##            return ("OK")
##        else:
##            print ("Erreur http: ", response.status_code)
##            return None
##    except Exception as e:
##        print("Erreur lors de la récupération des parametre: ", e)
##        return None

#*****************************************************************************
#*****************************************************************************
def Update_Upgrade(ID_Machine):
    send_to_comm({
        "func":"Update_Upgrade",
        "args": {
            "ID_Machine": ID_Machine
            }
        })
    
##    try:
##        response = requests.get("http://suivi-ledistrib.fr/Connexion/ConfigUpdate.php?table=Statut&data1=" + ID_Machine + "&data2=Upgrade&data3=0", headers=headers)
##        if response.status_code == 200:
##            return ("OK")
##        else:
##            print ("Erreur http: ", response.status_code)
##            return None
##    except Exception as e:
##        print("Erreur lors de la récupération des parametre: ", e)
##        return None

#*****************************************************************************
#*****************************************************************************
def Update_Reboot(ID_Machine):
    send_to_comm({
        "func":"Update_Reboot",
        "args": {
            "ID_Machine": ID_Machine
            }
        })
    
##    try:
##        response = requests.get("http://suivi-ledistrib.fr/Connexion/ConfigUpdate.php?table=Statut&data1=" + ID_Machine + "&data2=Reboot&data3=0", headers=headers)
##        if response.status_code == 200:
##            return ("OK")
##        else:
##            print ("Erreur http: ", response.status_code)
##            return None
##    except Exception as e:
##        print("Erreur lors de la récupération des parametre: ", e)
##        return None


#*****************************************************************************
#*****************************************************************************
def Insere_Historique(ID_Machine, NuCasier, Prix, Error, Temp):
        send_to_comm({
        "func":"Insere_Historique",
        "args": {
            "ID_Machine": ID_Machine,
            "NuCasier": NuCasier,
            "Prix": Prix,
            "Error": Error,
            "Temp": Temp
            }
        })

##    try:
##        response = requests.get("http://suivi-ledistrib.fr/Connexion/Ecrire.php?table=Historique&data1=" + ID_Machine + "&data2=" + str(NuCasier) + "&data3=" + str(Prix) + "&data4=" + str(Error) + "&data5=" + str(Temp), headers=headers)
##        if response.status_code == 200:
##            return ("OK")
##        else:
##            print ("Erreur http: ", response.status_code)
##            return None
##    except Exception as e:
##        print("Erreur lors de la récupération des parametre: ", e)
##        return None

#*****************************************************************************
#*****************************************************************************
def Insere_Alerte(ID_Machine, Alerte, Error):
    send_to_comm({
        "func":"Insere_Alerte",
        "args": {
            "ID_Machine": ID_Machine,
            "Alerte": Alerte,
            "Error": Error
            }
        })
    
##    try:
##        response = requests.get("http://suivi-ledistrib.fr/Connexion/Ecrire.php?table=Alerte&data1=" + ID_Machine + "&data2=" + Alerte + "&data3=" + str(Error), headers=headers)
##        if response.status_code == 200:
##            return ("OK")
##        else:
##            print ("Erreur http: ", response.status_code)
##            return None
##    except Exception as e:
##        print("Erreur lors de la récupération des parametre: ", e)
##        return None

#*****************************************************************************
#*****************************************************************************
def Insere_Evenement(ID_Machine, Description):
    send_to_comm({
        "func":"Insere_Evenement",
        "args": {
            "ID_Machine": ID_Machine,
            "Description": Description
            }
        })

##    try:
##        response = requests.get("http://suivi-ledistrib.fr/Connexion/Ecrire.php?table=Evenement&data1=" + ID_Machine + "&data2=" + Description, headers=headers)
##        if response.status_code == 200:
##            return ("OK")
##        else:
##            print ("Erreur http: ", response.status_code)
##            return None
##    except Exception as e:
##        print("Erreur lors de la récupération des parametre: ", e)
##        return None

#*****************************************************************************
#*****************************************************************************
def internet_ok(timeout=1):
    try:
        socket.setdefaulttimeout(timeout)
        socket.socket(socket.AF_INET, socket.SOCK_STREAM).connect(("8.8.8.8",53))
        return True
    except Exception:
        return False





#*****************************************************************************
#*****************************************************************************


   
