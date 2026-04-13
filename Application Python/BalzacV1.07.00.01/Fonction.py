#!/usr/bin/python3
# -*-coding: UTF-8 -*-
#********************************************************************
# FileName: Fonction.py     
#      
# Date:            22/04/2025
# Company:         RHEA Electronique
# Author           Date                 Comment         Version
# PG               22/04/2025           Original        1.00.00
# ********************************************************************
import json
from time import sleep

rep_Image = "/home/pi/BalzacV1/Image/"
rep_Parametre = "/home/pi/BalzacV1/Parametre/"

#*****************************************************************************
#*****************************************************************************
# Initialisation registre I2C
#*****************************************************************************
#*****************************************************************************
NbCasierMax = 51

#*****************************************************************************
# Section : Lit le fichier parametre.json (prix, code, statut des casiers)
#*****************************************************************************
#*****************************************************************************
def Lit_Parametre():
    Prix = []
    CodeCasier = []
    Statut = []
# Lit le fichier paramètres
    with open(rep_Parametre + 'Parametre.json','r') as infile:
        Donnees= json.load(infile)
    infile.close()
# Lit la temperature de consigne    
    ConsigneTemperature = Donnees.get('Temperature')
    CEtalonnageAmbian = (Donnees.get('EtalonnageAmbian'))
    CEtalonnageEvaporateur = (Donnees.get('EtalonnageEvaporateur'))
# Crée les listes prix, code et statut
    for i in range (1,NbCasierMax+1):
    	exec("Prix.append(Donnees.get('Prix" + str(i) + "'))")
    	exec("CodeCasier.append(Donnees.get('Code" + str(i) + "'))")
    	exec("Statut.append(Donnees.get('Statut" + str(i) + "'))")
    return Prix, CodeCasier, Statut, ConsigneTemperature, CEtalonnageEvaporateur, CEtalonnageAmbian

#*****************************************************************************
# Section : Lit le fichier parametre.json (prix, code des casiers)
#*****************************************************************************
#*****************************************************************************
def Lit_Parametre_Sans_Statut():
    Prix = []
    CodeCasier = []
# Lit le fichier paramètres
    with open(rep_Parametre + 'Parametre.json','r') as infile:
        Donnees= json.load(infile)
    infile.close()
# Crée les listes prix, code et statut
    for i in range (1,NbCasierMax+1):
    	exec("Prix.append(Donnees.get('Prix" + str(i) + "'))")
    	exec("CodeCasier.append(Donnees.get('Code" + str(i) + "'))")
    return Prix, CodeCasier

#*****************************************************************************
# Section : Ecrit le fichier parametre.json
#*****************************************************************************
#*****************************************************************************
def Ecrit_Parametre(Prix, CodeCasier, Statut, ConsigneTemperature,CEtalonnageEvaporateur,CEtalonnageAmbian):
# Crée le dictionnaire
    Donnees = {}
    Donnees["Temperature"] = ConsigneTemperature
    Donnees["EtalonnageEvaporateur"] = CEtalonnageEvaporateur
    Donnees["EtalonnageAmbian"] = CEtalonnageAmbian
    for i in range (1,NbCasierMax+1):
        exec('Donnees["Prix' + str(i) + '"] = Prix[' + str(i-1) + ']')
        exec('Donnees["Code' + str(i) + '"] = CodeCasier[' + str(i-1) + ']')
        exec('Donnees["Statut' + str(i) + '"] = Statut[' + str(i-1) + ']')
# Ecrit le fichier paramètres
    with open (rep_Parametre + 'Parametre.json', 'w') as outfile:
        json.dump(Donnees, outfile, indent=4)
    outfile.close()

#*****************************************************************************
# Section : Lit le fichier de configuration
#*****************************************************************************
#*****************************************************************************
def Lit_Config():
# Lit le fichier paramètres
    with open(rep_Parametre + 'Config.json','r') as infile:
        Donnees= json.load(infile)
    infile.close()
    FichierMenu = Donnees.get('Menu')
    FichierAction = Donnees.get('Actionneur')
    CodeExploitant = Donnees.get('CodeExploitant')
    TelExploitant= Donnees.get('NumeroExploitant')
    
    AlerteMini = float(Donnees.get('AlerteMini'))
    AlerteMaxi = float(Donnees.get('AlerteMaxi'))
    Hysteresis = float(Donnees.get('Hysteresis'))
    ID_Machine = Donnees.get('ID_Machine')
    Periode = int(Donnees.get('Periode'))
    GroupFroid = Donnees.get('GroupFroid')
    return FichierMenu, FichierAction, CodeExploitant, TelExploitant, AlerteMini, AlerteMaxi, Hysteresis, ID_Machine, Periode, GroupFroid

#*****************************************************************************
# Section : Ecrit le fichier de configuration
#*****************************************************************************
#*****************************************************************************
def Ecrit_Config(NbCasier, CodeExploitant, TelExploitant, AlerteMini, AlerteMaxi, Hysteresis, ID_Machine, Periode, GroupFroid):
# Ecrit le fichier paramètres
    if (NbCasier == "15") or (NbCasier == "17") or (NbCasier == "34") or (NbCasier == "50"):
        Donnees = {
	    "Menu" : "Menu" + NbCasier + ".json",
	    "Actionneur" : "Actionneur" + NbCasier + ".json",
	    "CodeExploitant" : CodeExploitant,
	    "NumeroExploitant" : TelExploitant,
	    "Hysteresis" : Hysteresis,
	    "AlerteMini" : AlerteMini,
	    "AlerteMaxi" : AlerteMaxi,
	    "ID_Machine": ID_Machine,
	    "Periode": Periode,
	    "GroupFroid": GroupFroid
        }
        with open(rep_Parametre + 'Config.json','w') as outfile:
            json.dump(Donnees, outfile, indent=4)
        outfile.close()











