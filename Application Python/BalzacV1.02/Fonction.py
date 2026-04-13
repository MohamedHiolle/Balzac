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
# Crée les listes prix, code et statut
    for i in range (1,NbCasierMax+1):
    	exec("Prix.append(Donnees.get('Prix" + str(i) + "'))")
    	exec("CodeCasier.append(Donnees.get('Code" + str(i) + "'))")
    	exec("Statut.append(Donnees.get('Statut" + str(i) + "'))")
    return Prix, CodeCasier, Statut, ConsigneTemperature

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
def Ecrit_Parametre(Prix, CodeCasier, Statut, ConsigneTemperature):
# Crée le dictionnaire
    Donnees = {}
    Donnees["Temperature"] = ConsigneTemperature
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
    EtalonnageAmbian = Donnees.get('EtalonnageAmbian')
    EtalonnageEvaporateur = Donnees.get('EtalonnageEvaporateur')
    AlerteMini = Donnees.get('AlerteMini')
    AlerteMaxi = Donnees.get('AlerteMaxi')
    Hysteresis = Donnees.get('Hysteresis')
    return FichierMenu, FichierAction, CodeExploitant, TelExploitant, EtalonnageAmbian, EtalonnageEvaporateur, AlerteMini, AlerteMaxi, Hysteresis
