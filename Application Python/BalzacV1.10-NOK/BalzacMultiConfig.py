#!/usr/bin/python3
# -*-coding: UTF-8 -*-
#********************************************************************
# Paramètrage du banc test
#********************************************************************

#********************************************************************
# FileName: Balzac.py     
#      
# Date:            13/09/2021
# Company:         RHEA Electronique
# Author           Date                 Comment         Version
# PG               22/01/2025           Original        1.00.00
# PG               26/08/2025           Modif           1.06.00
# ********************************************************************
Version = "V1.10.00"
#*****************************************************************************
#*****************************************************************************
# Section : Fichier Include
#*****************************************************************************
#*****************************************************************************
import sys, os, shutil, pygame, subprocess, requests, socket
import json
import RPi.GPIO as GPIO

headers = {'User-Agent': 'Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:102.0)'}

from datetime import *
from pygame.locals import *
from smbus import SMBus
from time import sleep
from decimal import *
#*****************************************************************************
from MisePage0 import MisePage0
from MisePage1 import MisePage1
from MisePage2 import MisePage2
from MisePage3 import MisePage3
from MisePage4 import MisePage4
from MisePage5 import MisePage5
from MisePage6 import MisePage6
from MisePage7 import MisePage7
from MisePage8 import MisePage8
from MisePage9 import MisePage9
from MisePage10 import MisePage10
from MisePage11 import MisePage11
from MisePage12 import MisePage12
from MisePage13 import MisePage13
from MisePage14 import MisePage14
from MisePage15 import MisePage15
from MisePage16 import MisePage16
from MisePage17 import MisePage17
from MisePage18 import MisePage18
from Fonction_I2C import I2C_Ecrit_16bits, I2C_Lit_16bits, I2C_Ecrit_8bits, I2C_Ecrit_Tab_8bits, I2C_Lit_8bits, I2C_Lit_Tab_8bits, I2C_Voyant_NbCasier
from Fonction import Lit_Parametre, Lit_Parametre_Sans_Statut, Ecrit_Parametre, Lit_Config, Ecrit_Config
from SQL import Statut_info, Date_info, Update_parametre, Update_Statut, Insere_Evenement, Insere_Alerte

rep_Image = "/home/pi/BalzacV1/Image/"
rep_Parametre = "/home/pi/BalzacV1/Parametre/"

UnclutterON = 0

# Initialition du module
pygame.init()
# Création de la fenêtre de travail
ModeEcran = [1300,720]

echX = ModeEcran[0]/1600
echY = ModeEcran[1]/800
Fprincipale = pygame.display.set_mode((ModeEcran[0],ModeEcran[1]),NOFRAME)
pygame.display.set_caption("Balzac")

#*****************************************************************************
#*****************************************************************************
bus = SMBus(2)
TousPrix = 0
#*****************************************************************************
#*****************************************************************************
# Initialisation registre I2C
#*****************************************************************************
#*****************************************************************************
I2C_EtatAutomate = 0
I2C_status = 1
I2C_Porte = 2
tStatus = str(I2C_Porte)
I2C_Avance = 3
I2C_Annule = 4
tStatus += str(I2C_Annule)
I2C_Temperature = 5
I2C_Luminosite = 6
I2C_Frein = 7
I2C_Alim_Frein_Moteur = 8
tStatus += str(I2C_Alim_Frein_Moteur)
I2C_Froid = 9
I2C_Ventilateur = 10
tStatus += str(I2C_status)
I2C_Chauffage = 11
I2C_Alim = 12
I2C_cmdPaiement = 13
I2C_staPaiement = 14
I2C_PrixMAX = 15
I2C_Buzzer = 16
I2C_Seuil_ON = 17
I2C_Seuil_OFF = 18
I2C_Seuil_HS = 19
tStatus += str(I2C_Froid)
I2C_Flag_MDB = 20
I2C_Ck_Voyant = 21
I2C_Eclairage = 22
I2C_AcquiteAlarme = 23
I2C_AcquiteAlarme1 = 24
I2C_AcquiteAlarme2 = 25
I2C_Alarme = 26
tStatus += str(I2C_Luminosite)
I2C_Alarme1 = 27
tStatus += str(I2C_Frein)
I2C_Alarme2 = 28
I2C_E_BTN = 29
I2C_E_BTN1 = 30
I2C_E_BTN2 = 31
I2C_Capteur = 32
I2C_Capteur1 = 33
I2C_Capteur2 = 34
I2C_Voyant = 35
I2C_Voyant1 = 36
I2C_Voyant2 = 37
I2C_Verrou = 38
I2C_Verrou1 = 39
I2C_Verrou2 = 40
I2C_Compte = 41
I2C_Numero = 42
I2C_Action = 43
I2C_Etat = 44
I2C_Prix = 45
I2C_Produit = 46
I2C_EtatVente = 47
I2C_FlagMDB = 48
I2C_test = 49
I2C_Reboot = 50
I2C_TimeUart2 = 51
I2C_ResetMDB = 52

#*****************************************************************************
#*****************************************************************************
# Section : Lit un fichier Menu en Json est place dans les variables
#*****************************************************************************
#*****************************************************************************
def Menu_Json():
    #print ("Lit les boutons menu")
# lit le Fichier d'affichage des pages (Menu.Json)
    global NbPage, Nom, NbBouton, Bouton_X, Bouton_Y, Bouton_L, Bouton_H, Action, NbCasier, Echelle, Offset_x, Offset_y, Taille
    with open(rep_Parametre + FichierMenu,'r') as infile:
        Donnees = json.load(infile)
    infile.close ()
# Initialise les parametres
    Taille = Donnees.get("Taille")
    Offset_x = Donnees.get("PositionX")
    Offset_y = Donnees.get("PositionY")
    Echelle =  Donnees.get("Echelle")
    NbCasier = Donnees.get("NbCasier")
    NbPage = Donnees.get("NbPage")
    Nom = Donnees.get("Nom")
    for nombre in range (1, NbPage+1):
        var = "NbBouton" + str(nombre)
        NbBouton = NbBouton + Donnees.get(var)
        var = "Bouton" + str(nombre)+"_X"
        Bouton_X = Bouton_X + Donnees.get(var)
        var = "Bouton" + str(nombre)+"_Y"
        Bouton_Y = Bouton_Y + Donnees.get(var)
        var = "Bouton" + str(nombre)+"_L"
        Bouton_L = Bouton_L + Donnees.get(var)
        var = "Bouton" + str(nombre)+"_H"
        Bouton_H = Bouton_H + Donnees.get(var)
        var = "Action" + str(nombre)
        Action = Action + Donnees.get(var)

#*****************************************************************************
#*****************************************************************************
# Section : Lit un fichier Actionneur en Json est place dans les variables
#*****************************************************************************
#*****************************************************************************
def Action_Json():
    #print ("Lit les actionneurs")
# lit le Fichier d'affichage des actionneurs (Actionneur.Json)
    global NbPageObjet, NbObjet, Objet_X, Objet_Y, Objet_L, Objet_H, ActionObjet, InactionObjet, Image, Inactif, PosX, PosY, iPosX, iPosY, Etat, Disable
    with open(rep_Parametre + FichierAction,'r') as infile:
        Donnees = json.load(infile)
    infile.close ()
# Initialise les parametres
    NbPageObjet = Donnees.get("NbPageObjet")
    for nombre in range (1, NbPageObjet+1):
        var = "NbObjet" + str(nombre)
        NbObjet = NbObjet + Donnees.get(var)
        var = "Objet" + str(nombre)+"_X"
        Objet_X = Objet_X + Donnees.get(var)
        var = "Objet" + str(nombre)+"_Y"
        Objet_Y = Objet_Y + Donnees.get(var)
        var = "Objet" + str(nombre)+"_L"
        Objet_L = Objet_L + Donnees.get(var)
        var = "Objet" + str(nombre)+"_H"
        Objet_H = Objet_H + Donnees.get(var)
        var = "Action" + str(nombre)
        ActionObjet = ActionObjet + Donnees.get(var)
        var = "Inaction" + str(nombre)
        InactionObjet = InactionObjet + Donnees.get(var)
        var = "Image" + str(nombre)
        Image = Image + Donnees.get(var)
        var = "Inactif" + str(nombre)
        Inactif = Inactif + Donnees.get(var)
        var = "PosX" + str(nombre)
        PosX = PosX + Donnees.get(var)
        var = "PosY" + str(nombre)
        PosY = PosY + Donnees.get(var)
        var = "iPosX" + str(nombre)
        iPosX = iPosX + Donnees.get(var)
        var = "iPosY" + str(nombre)
        iPosY = iPosY + Donnees.get(var)
        var = "Etat" + str(nombre)
        Etat = Etat + Donnees.get(var)
        var = "Disable" + str(nombre)
        Disable = Disable + Donnees.get(var)
        
#*****************************************************************************
#*****************************************************************************
# Section : Gestion des touches menu sur un écran
#*****************************************************************************
#*****************************************************************************
def Gestion_Menu(tBouton): 	
    global Entrer_clavier, CoorX, CoorY
    if (event.pos[0] > Bouton_X[oBouton + iBouton]) and (event.pos[0] < (Bouton_X[oBouton + iBouton]+Bouton_L[oBouton + iBouton])) and (event.pos[1] > Bouton_Y[oBouton + iBouton]) and (event.pos[1] < (Bouton_Y[oBouton + iBouton]+Bouton_H[oBouton + iBouton])):
        Entrer_clavier = Action[oBouton + iBouton]
        CoorX = Bouton_X[oBouton + iBouton]
        CoorY = Bouton_Y[oBouton + iBouton]

#*****************************************************************************
#*****************************************************************************
# Section : Gestion des touches actionneur sur un écran
#*****************************************************************************
#*****************************************************************************
def Gestion_Actionneur(Numero):
    global Entrer_clavier, Entrer_code
    if (event.pos[0] > Objet_X[Numero]) and (event.pos[0] < (Objet_X[Numero] + Objet_L[Numero])) and (event.pos[1] > Objet_Y[Numero]) and (event.pos[1] < (Objet_H[Numero] + Objet_Y[Numero])):
        if (mPage == "Page7") or (mPage == "Page8"):
            Entrer_clavier = ""
            if Disable[Numero] == 0:
                if Etat[Numero] == 0:
                    Etat[Numero] = 1
                    Entrer_code = ActionObjet[Numero]
                    if Numero < 10:
                        exec("Fprincipale.blit(Image0" + str(Numero) + ", (PosX[Numero], PosY[Numero]))")
                    else:
                        exec("Fprincipale.blit(Image" + str(Numero) + ", (PosX[Numero], PosY[Numero]))")
                else:
                    Etat[Numero] = 0
                    Entrer_code = InactionObjet[Numero]
                    if Numero < 10:
                        exec("Fprincipale.blit(Inactif0" + str(Numero) + ", (PosX[Numero], PosY[Numero]))")
                    else:
                        exec("Fprincipale.blit(Inactif" + str(Numero) + ", (PosX[Numero], PosY[Numero]))")
            else:
                Entrer_code = ""
        else:
            Entrer_code = ""
            if Disable[Numero] == 0:
                if Etat[Numero] == 0:
                    Etat[Numero] = 1
                    Entrer_clavier = ActionObjet[Numero]
                    if Numero < 10:
                        exec("Fprincipale.blit(Image0" + str(Numero) + ", (PosX[Numero], PosY[Numero]))")
                    else:
                        exec("Fprincipale.blit(Image" + str(Numero) + ", (PosX[Numero], PosY[Numero]))")
                else:
                    Etat[Numero] = 0
                    Entrer_clavier = InactionObjet[Numero]
                    if Numero < 10:
                        exec("Fprincipale.blit(Inactif0" + str(Numero) + ", (PosX[Numero], PosY[Numero]))")
                    else:
                        exec("Fprincipale.blit(Inactif" + str(Numero) + ", (PosX[Numero], PosY[Numero]))")
            else:
                Entrer_clavier = ""

#*****************************************************************************
#****************************************************************************
# lit le statut dans la base
#*****************************************************************************
#*****************************************************************************
def MiseAjour_Parametre(vID_Machine):
    rep = Statut_info(vID_Machine)
# Mise à l'heure ? 1;1;2025/01/01;12:35;1
    retour = 0
    if rep:
        if rep[2:3] == "1":
            vDate = rep[9:11] + rep[12:14] + rep[15:17] + rep[18:20] + rep[4:8]
            os.system('sudo timedatectl set-ntp false')
            os.system('sudo date ' + vDate)
            retour += 1
# Mise à jour parametres ?
        if rep[:1] == "1":
            rep = Update_parametre(vID_Machine)
            if rep:
                Ecrit_Config(rep[8], rep[9], rep[10], rep[16], rep[17], rep[15], ID_Machine, rep[18], rep[13])
                Ecrit_Parametre(Prix,CodeCasier, Statut, rep[19], rep[12], rep[11])
                ConsigneTemperature = rep[19]
                CEtalonnageEvaporateur = rep[12]
                CEtalonnageAmbian = rep[11]
                retour += 2 
        Update_Statut(0, TemperatureCasier, TemperatureSecurite, ID_Machine, Version, int(DureeDegivrageForce/300), MA_Ventillateur, MA_Froid, MA_Chauffe)
    return retour

#*****************************************************************************
#*****************************************************************************
def internet_ok(timeout=2):
    try:
        socket.setdefaulttimeout(timeout)
        socket.socket(socket.AF_INET, socket.SOCK_STREAM).connect(("8.8.8.8",53))
        return True
    except Exception:
        return False

#*****************************************************************************
#*****************************************************************************
def Update_Casier():
    try:
        if not internet_ok():
            print ("Pas internet !!!")
            return None
        response = requests.get("http://suivi-ledistrib.fr/Connexion/Casier.php?data1=" + str(Prix) + "&data2=" + str(CodeCasier) + "&data3=" + str(Statut) + "&data4=" + ID_Machine, headers=headers)
        if response.status_code == 200:
            return ("OK")
        else:
            print ("Erreur http: ", response.status_code)
            return None
    except Exception as e:
        print("Erreur lors de la récupération des parametre: ", e)
        return None

#*****************************************************************************
#****************************************************************************
# Section : Déclaration des variables
#*****************************************************************************
#*****************************************************************************
EnregistreParametre = 0
CodeSaisiExploitant = ""
CodeExploitant = "0000"
ConsigneTemperature = 4.0
CEtalonnageEvaporateur = 0.0
CEtalonnageAmbian = 0.0
Etalonnage = 0
AlerteMini = 0
AlerteMaxi = 9
Hysteresis = 2.0
Froid = "Froid"
MA_Froid = 0
MA_Chaufe = 0
MA_Ventilateur = 0
DureeFroid = 0
DureeDegivrageForce = 0
# Variable pour les couleurs des casiers l'offset de position + taille
Offset_x = 0
Offset_y = 0
Taille = 50
GREEN = (0,255,0)
GREY = (200,200,200)
WHITE = (255,255,255)
BLACK = (0,0,0)
# Variable de l'automatisme
Prix = []
CodeCasier = []
Statut = []
PrixTotal = 0.0
ClignotePayer = 0
PrixSaisiExploitant = ""
CodeClickExploitant = ""
CodeClickClient = ""
CodeP = ""
Entrer_code = ""
Entrer_clavier = ""     
touche = ""
Page = 0
mPage = "Page0"
NbCasierMax = 51
Timeout = 0
TimeoutTemperature = 0
RetourVeille = 0
exploi = 0
seconde = 0
TemperatureCasier = 20
TemperatureSecurite = 10
ProblemeCasier = 0
DejaResetMDB = 0
# Variable pour la gestion des menus et actionneurs
NbBouton = []
Bouton_X = []
Bouton_Y = []
Bouton_L = []
Bouton_H = []
Action = []
NbObjet = []
Objet_X = []
Objet_Y = []
Objet_L = []
Objet_H = []
ActionObjet = []
InactionObjet = []
Image = []
Inactif = []
PosX = []
PosY = []
iPosX = []
iPosY = []
Etat = []
Disable = []

# Constante
Vide = 0
PrixVide = 0
Plein = 1
PrixPlein = 1
Selectionner = 2
ClickCollectVide = 3
ClickCollectPlein = 4
Remplissage = 10
PanneCasier = 20
Ouvert = 0
Ferme = 1
Panne = 2
TempoBobine = 20
TempoBobineLong = 40
BipSelection = 50
BipOuverture = 200
RASPayement = 0
DemandePayement = 1
PayementAutorise = 2
PayementNonAutorise = 3
ValiderPayement = 4
AnnulerPayement = 5
ObjetPage = 1
MA_Froid = 0
MA_Chauffe = 0
MA_Ventillateur = 0
veille = 300
point = 0

# Code erreur alerte
AlertePbOuvertureCasier = 1
AlerteBoucleSerrure = 2
AlerteFroidON = 10
AlerteFroidOFF = 11
DegivrageForce = 12
TemperatureBasse = 13
TemperatureHaute = 14
ModeExploitant = 20

EnvoiErreurCasier = [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
EnvoiErreur = [0,0,0,0,0,0,0,0,0,0]

# Eteint le TPE
I2C_Ecrit_8bits(0, I2C_Alim, bus)
sleep(0.1)

# Lit le fichier de configuration de la machine
FichierMenu, FichierAction, CodeExploitant, TelExploitant, AlerteMini, AlerteMaxi, Hysteresis, ID_Machine, Periode, Froid = Lit_Config()
TempTrameConfig = ((Periode - 10) * 5)

# Lit le fichier menu en fonction de la configuration (Config.json)
Menu_Json()
# Charge et convertit les images des menus
for iPage in range (0, NbPage):
    foo = "Page"+str(iPage)
    exec(foo + " = pygame.image.load ('/home/pi/BalzacV1/' + Nom[" + str(iPage) + "]).convert()")
    exec(foo + " = pygame.transform.scale(" + foo + ", (int(1600*echX), int(800*echY)))")

# Lit le fichier actionneur en fonction de la configuration de la machine (Config.json)
Action_Json()
# Charge et convertit les images des actionneurs actifs
oObjet = 0
for pObjet in range (0, NbPageObjet):
    for iObjet in range (oObjet, oObjet + NbObjet[pObjet]):
        if iObjet < 10:
            foo = "Image0"+str(iObjet)
        else:
            foo = "Image"+str(iObjet)
        exec(foo + " = pygame.image.load (rep_Image + Image[" + str(iObjet) + "]).convert()")
    oObjet = oObjet + NbObjet[pObjet]
# Charge et convertit les images des actionneurs inactifs
oObjet = 0
for pObjet in range (0, NbPageObjet):
    for iObjet in range (oObjet, oObjet + NbObjet[pObjet]):
        if iObjet < 10:
            foo = "Inactif0"+str(iObjet)
        else:
            foo = "Inactif"+str(iObjet)
        exec(foo + " = pygame.image.load (rep_Image + Inactif[" + str(iObjet) + "]).convert()")
    oObjet = oObjet + NbObjet[pObjet]

BoutonPayer = pygame.image.load ("/home/pi/BalzacV1/Image/BoutonPayer.png").convert()
SurBoutonPayer = pygame.image.load ("/home/pi/BalzacV1/Image/SurBoutonPayer.png").convert()
blanc = pygame.image.load ("/home/pi/BalzacV1/Image/blanc.png").convert()
BoutonOFF = pygame.image.load ("/home/pi/BalzacV1/Image/BoutonOFF.png").convert()

# **********************************************************************
# **********************************************************************
# Programme principal
# **********************************************************************
# **********************************************************************
Run = 1
# Affiche unrectangle blanc ?? !!!!!!!!!!!!!!!!! A vérifier !!!!!!!!!!!!!!!!!!!!!!!!!!!
image_rect  = (0,0)
Fprincipale.fill(WHITE)

MisePage17(Fprincipale, Page17)
# Affiche sur l'écran
pygame.display.flip()

#sleep(60)
# Met à jour la date
rep = Date_info()
if rep:
    vDate = rep[5:7] + rep[8:10] + rep[11:13] + rep[14:16] + rep[0:4]
    print (vDate)
    os.system('sudo timedatectl set-ntp false')
    os.system('sudo date ' + vDate)

Insere_Evenement(ID_Machine, "Run distributer")
# charge le fichier des casiers
Insere_Evenement(ID_Machine, "Loading parameters")
Prix, CodeCasier, Statut, ConsigneTemperature, CEtalonnageEvaporateur, CEtalonnageAmbian = Lit_Parametre()
Insere_Evenement(ID_Machine, "Loaded parameters")

# boot carte mère
Insere_Evenement(ID_Machine, "Boot CM")
I2C_Ecrit_8bits(0x55, I2C_Reboot, bus)    
sleep(1)
# boot TPE
Insere_Evenement(ID_Machine, "Boot TPE")
I2C_Ecrit_8bits(1, I2C_Alim, bus)

# MB : plus besoin de tempo 
#sleep(85)

Insere_Evenement(ID_Machine, "Operational distributer")
# Envoi la configuration des casiers à la base
Update_Casier()

# Affiche la page 0 (accueil)
PrixTotal, CodeSaisiExploitant, Etat, Statut = MisePage0(Fprincipale, Page0, Etat, NbCasier, bus, Statut, CodeCasier)

while Run:
# si page groupe froid alors pas de reboot TPE
    if mPage == "Page9":
        I2C_Ecrit_16bits(1000, I2C_test, bus)
    
# Envoi trame Config et demande si mise a jour parametre
    TempTrameConfig += 1
    if TempTrameConfig >= (Periode * 5):
        print ("Envoi alive + vérifie si MàJ paramètres")
        rep = MiseAjour_Parametre(ID_Machine)
        if rep >= 2:
            Insere_Evenement(ID_Machine, "Update parameters")
# Lit le fichier de configuration de la machine
            FichierMenu, FichierAction, CodeExploitant, TelExploitant, AlerteMini, AlerteMaxi, Hysteresis, ID_Machine, Periode, Froid = Lit_Config()
            TempTrameConfig = ((Periode - 10) * 5)
            Insere_Evenement(ID_Machine, "Loaded parameters")
        else:
            TempTrameConfig = 0
# Vérifie si alim TPE on
    AlimTPE = I2C_Lit_8bits(I2C_Alim, bus)
    if AlimTPE == 0:
        Insere_Evenement(ID_Machine, "Perte Comm TPE, Boot TPE")
        I2C_Ecrit_8bits(0x55, I2C_Reboot, bus)    
        sleep(1)
        I2C_Ecrit_8bits(1, I2C_Alim, bus)
        sleep(1)

# limite les écriture sur la carte SD
    if mPage == "Page0":
        if EnregistreParametre == 1:
            EnregistreParametre = 0
            Ecrit_Parametre(Prix, CodeCasier, Statut, ConsigneTemperature, CEtalonnageEvaporateur,CEtalonnageAmbian)
            Update_Casier()
# vérifie le bon foncvtionnement des casiers
        StatutPanne = I2C_Lit_Tab_8bits(I2C_Capteur, 17, bus)
        if NbCasier > 17:
            StatutPanne += I2C_Lit_Tab_8bits(I2C_Capteur1, 17, bus)
        if NbCasier > 34:
            StatutPanne += I2C_Lit_Tab_8bits(I2C_Capteur2, 17, bus)
        if (len(StatutPanne) == 17) or (len(StatutPanne) == 34) or (len(StatutPanne) == 51):
            for i in range (0, NbCasier):
                if StatutPanne[i] == Panne:
                    if EnvoiErreurCasier[i] == 0:
                        EnvoiErreurCasier[i] = 1
                        Disable[i+ObjetPage] = 1
                        #Statut[i] = PanneCasier
                        Insere_Alerte(ID_Machine, "Vérifier le casier : " + str(i+1), AlerteBoucleSerrure)
                else:
                    Disable[i+ObjetPage] = 0
                    EnvoiErreurCasier[i] = 0

# Réaffiche les voyant des casiers
    if (mPage == "Page0"):
        if veille > 0:
            veille -= 1
        else:
            #print ("Réaffiche")
            PrixTotal, CodeSaisiExploitant, Etat, Statut = MisePage0(Fprincipale, Page0, Etat, NbCasier, bus, Statut, CodeCasier)
            veille = 300
    else:
        veille = 300
    #print (veille)


# **********************************************************************
# **********************************************************************
# Gestion du groupe froid
# **********************************************************************
# **********************************************************************
    data = I2C_Lit_Tab_8bits(I2C_Temperature, 4, bus)
    sleep(0.1)
# température
    if data != "error":
        TemperatureCasier = ((int(data[1])*256) + int(data[0])-350)/10 + float(CEtalonnageAmbian)
        TemperatureSecurite = ((int(data[3])*256) + int(data[2])-350)/10 + float(CEtalonnageEvaporateur)
    else:
        TemperatureCasier = 4
        TemperatureSecurite = 4
# Gestion du groupe froid
    if Froid == "Froid":
# C3 (Ventilateur)
        MA_Ventillateur = 1
# C1 (rechauffeur)
        if TemperatureCasier < float(ConsigneTemperature) - 3:
            MA_Chauffe = 1
        if TemperatureCasier > float(ConsigneTemperature) - float(Hysteresis):
            MA_Chauffe = 0
# C2 (compresseur)
        if (TemperatureCasier >= float(ConsigneTemperature)) and (TemperatureSecurite > 0):
            MA_Froid = 1
        if (TemperatureCasier < float(ConsigneTemperature) - float(Hysteresis)) or (DureeFroid >= 13500): # environ 45mn -> (45*60)/sleep(0.2)
            MA_Froid = 0
        if MA_Froid == 1:
            DureeFroid += 1
        else:
            DureeFroid = 0
    else:
        MA_Froid = 0
        MA_Ventillateur = 0
        MA_Chauffe = 0
# Degivrage force
    if DureeDegivrageForce != 0:
        DureeDegivrageForce -= 1
        if DureeDegivrageForce == 0:
            MA_Froid = 0
            MA_Chauffe = 0
            MA_Ventillateur = 0
        else:
            MA_Froid = 0
            MA_Chauffe = 1
            MA_Ventillateur = 1
# Envoi des commandes du groupe froid
    I2C_Ecrit_8bits(MA_Ventillateur,I2C_Ventilateur, bus)    
    I2C_Ecrit_8bits(MA_Froid,I2C_Froid, bus)    
    I2C_Ecrit_8bits(MA_Chauffe,I2C_Chauffage, bus)
# Gestion erreur température
    if TemperatureCasier < float(AlerteMini):
        TimeoutTemperature += 1
        if (EnvoiErreur[0] == 0) and (Froid == "Froid") and (TimeoutTemperature == 1200):
            EnvoiErreur[0] = 1
            Insere_Alerte(ID_Machine, "Alerte température : " + str(TemperatureCasier) + "°C", TemperatureBasse)
    elif TemperatureCasier > (float(ConsigneTemperature) - float(Hysteresis)):
        EnvoiErreur[0] = 0
        
    if TemperatureCasier > float(AlerteMaxi):
        TimeoutTemperature += 1
        if (EnvoiErreur[1] == 0) and (Froid == "Froid") and (TimeoutTemperature == 1200):
            EnvoiErreur[1] = 1
            Insere_Alerte(ID_Machine, "Alerte température : " + str(TemperatureCasier) + "°C", TemperatureHaute)
    elif TemperatureCasier < float(ConsigneTemperature):
        EnvoiErreur[1] = 0

    if (TemperatureCasier >= float(AlerteMini)) and (TemperatureCasier <= float(AlerteMaxi)):
        TimeoutTemperature = 0
        

# **********************************************************************
# **********************************************************************
# Gestion du timeout ouverture
# **********************************************************************
# **********************************************************************
    if Timeout != 0:
        Timeout -= 1
        if Timeout == 0:
            for i in range (0, NbCasier):
                if Statut[i] == Selectionner:
                    if CodeCasier[i] != "":
                        Statut[i] = ClickCollectVide
                        EnregistreParametre = 1
                    else:
                        Statut[i] = PrixVide
                        EnregistreParametre = 1
            if ProblemeCasier == 0:
                Page = 0
                mPage = "Page0"
                PrixTotal, CodeSaisiExploitant, Etat, Status = MisePage0(Fprincipale, Page0, Etat, NbCasier, bus, Statut, CodeCasier)
            else:
                Insere_Alerte(ID_Machine, "Problème ouverture casier : " + str(i+1), AlertePbOuvertureCasier)
                Page = 16
                mPage = "Page16"
                MisePage16(Fprincipale, Page16, TelExploitant)
                ProblemeCasier = 0
# Affiche sur l'écran
            pygame.display.flip()

# **********************************************************************
# **********************************************************************
# Gestion du timeout retour ecran veille
# **********************************************************************
# **********************************************************************
    if RetourVeille != 0:
        RetourVeille -= 1
        if RetourVeille == 0:
            Page = 0
            mPage = "Page0"
            PrixTotal, CodeSaisiExploitant, Etat, Status = MisePage0(Fprincipale, Page0, Etat, NbCasier, bus, Statut, CodeCasier)
            pygame.display.flip() 
# **********************************************************************
# **********************************************************************
# Gestion remplissage des casiers (page3)
    if mPage == "Page3":
        StatutCasier = I2C_Lit_Tab_8bits(I2C_Capteur, 17, bus)
        if NbCasier > 17:
            StatutCasier += I2C_Lit_Tab_8bits(I2C_Capteur1, 17, bus)
        if NbCasier > 34:
            StatutCasier += I2C_Lit_Tab_8bits(I2C_Capteur2, 17, bus)
        for i in range (0, NbCasier):
            if (StatutCasier[i] == Ferme) and (Statut[i] == Remplissage):
                if CodeCasier[i] != "":
                    Statut[i] = ClickCollectPlein
                else:
                    Statut[i] = PrixPlein
                EnregistreParametre = 1
                MisePage3(Fprincipale, Page3, NbCasier, bus, Objet_X, Objet_Y, Objet_L, Objet_H, Taille, Prix, CodeCasier, Statut)
# Affiche sur l'écran
                pygame.display.flip()
        sleep(0.2)
# **********************************************************************
# Fait clignoter le bouton payer si PrixTotal > 0
    if (mPage == "Page1"):
        if (PrixTotal > 0) and (ClignotePayer == 1):
            ClignotePayer = 0
            Fprincipale.blit(SurBoutonPayer, (32,513))            
        else:
            ClignotePayer = 1
            Fprincipale.blit(BoutonPayer, (32,513))            
        pygame.display.flip()        
# **********************************************************************
# Raffraichit la température        
    if (mPage == "Page9"):
# Afficher les température
        Fprincipale.blit(blanc,(0,0))

        font = pygame.font.Font(None, 30)
        text = str(TemperatureCasier) + "°C"
        text_surface1 = font.render(text, True, BLACK)
        text_rotate1 = pygame.transform.rotate(text_surface1, -90)
        text_position1 = (20,20)
        Fprincipale.blit(text_rotate1,text_position1)
            
        font = pygame.font.Font(None, 30)
        text = str(TemperatureSecurite) + "°C"
        text_surface1 = font.render(text, True, BLACK)
        text_rotate1 = pygame.transform.rotate(text_surface1, -90) 
        text_position1 = (20,630)
        Fprincipale.blit(text_rotate1,text_position1)

        if Froid == "NoFroid":
            Fprincipale.blit(BoutonOFF, (890, 394))
        pygame.display.flip()

    if (DureeDegivrageForce > 0):
# Afficher le temps restant chauffage forcé
        Fprincipale.blit(blanc,(0,0))

        font = pygame.font.Font(None, 30)
        text = "Dégivrage en cours, temps restant : " + str(int(DureeDegivrageForce/300)) + " mn " #+ str(int(RetourVeille/300))
        text_surface1 = font.render(text, True, BLACK)
        text_rotate1 = pygame.transform.rotate(text_surface1, -90)
        text_position1 = (20,20)
        Fprincipale.blit(text_rotate1,text_position1)
        pygame.display.flip()


# Gestion de point dans le prix
    if (mPage == "Page5"):
        point = 0

        

# **********************************************************************
# **********************************************************************
# Gestion des actions sur l'écran
# **********************************************************************
# **********************************************************************
    for event in pygame.event.get():
        if event.type == QUIT:
            Run = 0
        if event.type == MOUSEBUTTONDOWN:
# Efface le pointeur de la sourie
#            if UnclutterON == 0:
#                os.system('unclutter -idle 0 &')
#                UnclutterON = 1

# Interdit le retour en veille si on appuie sur l'écran
            if (DureeDegivrageForce == 0):
                RetourVeille = 3000     # 3000 environ 10 mn
                
            Entrer_clavier = ''
            Entrer_code = ''
# **********************************************************************
# Quel objet actionné ?
            oObjet = 0
            for iPage in range (0, NbPageObjet):
                if Page == iPage:
                    for iObjet in range (0, NbObjet[iPage]):
                        Gestion_Actionneur(oObjet + iObjet)
                        if Entrer_clavier != "":
                            break
                        if Entrer_code != "":
                            break
# Evenement de l'objet actionné
                oObjet = oObjet + NbObjet[iPage]

# **********************************************************************
# **********************************************************************
            if Entrer_code != "":
# **********************************************************************
                if mPage == "Page7":
# Page popup entrer prix exploitant
                    if (Entrer_code == ".") or (Entrer_code == "0") or (Entrer_code == "1") or (Entrer_code== "2") or (Entrer_code == "3") or (Entrer_code == "4") or (Entrer_code == "5") or (Entrer_code == "6") or(Entrer_code == "7") or (Entrer_code == "8") or (Entrer_code == "9"):
# Saisi du prix sur le clavier virtuel
                        if (Entrer_code != ".") or (point == 0):
                            PrixSaisiExploitant += Entrer_code 
                            font = pygame.font.Font(None, 70)
                            text_surface1 = font.render(PrixSaisiExploitant, True, BLACK)
                            text_rotate1 = pygame.transform.rotate(text_surface1, -90)
                            text_position1 = (700,250)
                            Fprincipale.blit(text_rotate1, text_position1)
                        if (Entrer_code == "."):
                            point = 1
                    if (Entrer_code == "Enter" and TousPrix == 0):
                        if PrixSaisiExploitant == "":
                            PrixSaisiExploitant = "0"
# Prix saisi -> Enregistrer le prix dans le fichier
                        exec("Prix[" + str(int(numero)-1) + "] = PrixSaisiExploitant ")
                        exec("CodeCasier[" + str(int(numero)-1) + "] = ''")
                        EnregistreParametre = 1
                        Page = 5
                        mPage = "Page5"
                        MisePage5(Fprincipale, bus, Page5, NbCasier, Objet_X, Objet_Y, Objet_L, Objet_H, Offset_x, Offset_y, Taille, Prix, Statut)
                        Insere_Evenement(ID_Machine, "Prix " + str(PrixSaisiExploitant) + " sur casier " + str(numero))
                        PrixSaisiExploitant = ""
                    if Entrer_code == "Enter" and TousPrix == 1:
                        if PrixSaisiExploitant == "":
                            PrixSaisiExploitant = "0"
                        for i in range (1, NbCasier+1):
                            exec("Prix[" + str(int(i)-1) + "] = PrixSaisiExploitant ")
                            exec("CodeCasier[" + str(int(i)-1) + "] = ''")
                            EnregistreParametre = 1
                            Page = 5
                            mPage = "Page5"
                            MisePage5(Fprincipale, bus, Page5, NbCasier, Objet_X, Objet_Y, Objet_L, Objet_H, Offset_x, Offset_y, Taille, Prix, Statut)
                        TousPrix = 0
                        PrixSaisiExploitant = ""
# **********************************************************************
                if mPage == "Page8":
# Page popup entrer code click/collect exploitant
                    if (Entrer_code == "0") or (Entrer_code == "1") or (Entrer_code== "2") or (Entrer_code == "3") or (Entrer_code == "4") or (Entrer_code == "5") or (Entrer_code == "6") or(Entrer_code == "7") or (Entrer_code == "8") or (Entrer_code == "9"):
# Saisi du code sur le clavier virtuel
                        CodeClickExploitant += Entrer_code
                        font = pygame.font.Font(None, 70)
                        text_surface1 = font.render(CodeClickExploitant, True, BLACK)
                        text_rotate1 = pygame.transform.rotate(text_surface1, -90)
                        text_position1 = (700,250)
                        Fprincipale.blit(text_rotate1,text_position1)
                    if Entrer_code == "Enter":
# Code saisi -> Enregistrer le code dans le fichier
                        exec("CodeCasier[" + str(int(numero)-1) + "] = '" + CodeClickExploitant + "'")
                        exec("Prix[" + str(int(numero)-1) + "] = '0'")
                        EnregistreParametre = 1
                        Page = 6
                        mPage = "Page6"
                        MisePage6(Fprincipale, bus, Page6, NbCasier, Objet_X, Objet_Y, Objet_L, Objet_H, Offset_x, Offset_y, Taille, CodeCasier, Statut)
                        Insere_Evenement(ID_Machine, "Code " + CodeClickExploitant + " sur casier " + str(numero))
                        CodeClickExploitant = ""
# **********************************************************************
# **********************************************************************
# Gestion des actionneurs                   
            if Entrer_clavier != "":
# **********************************************************************
# **********************************************************************
# Mode exploitant -> 3 clicks en 3 secondes
                if Entrer_clavier == "Froid":
                    Froid = "Froid"
                    Insere_Alerte(ID_Machine, "Groupe froid ON", AlerteFroidON)
                if Entrer_clavier == "NoFroid":
                    Froid = "NoFroid"
                    Insere_Alerte(ID_Machine, "Groupe froid OFF", AlerteFroidON)
                if (Entrer_clavier == "Temperature+") and (float(ConsigneTemperature) < 25):
                    ConsigneTemperature = str(float(ConsigneTemperature) + 0.5)
                    MisePage9(Fprincipale, Page9, ConsigneTemperature,CEtalonnageEvaporateur,CEtalonnageAmbian)
                    EnregistreParametre = 1
                if (Entrer_clavier == "Temperature-") and (float(ConsigneTemperature) > 4):
                    ConsigneTemperature = str(float(ConsigneTemperature) - 0.5)
                    MisePage9(Fprincipale, Page9, ConsigneTemperature,CEtalonnageEvaporateur,CEtalonnageAmbian)
                    EnregistreParametre = 1
                if (Entrer_clavier =="Evaporateur+") and (float(CEtalonnageEvaporateur) < 10):
                    CEtalonnageEvaporateur = str(float(CEtalonnageEvaporateur) + 0.5)
                    MisePage9(Fprincipale, Page9, ConsigneTemperature,CEtalonnageEvaporateur,CEtalonnageAmbian)
                    EnregistreParametre = 1
                if (Entrer_clavier =="Evaporateur-") and (float(CEtalonnageEvaporateur) > -10):
                    CEtalonnageEvaporateur = str(float(CEtalonnageEvaporateur) - 0.5)
                    MisePage9(Fprincipale, Page9, ConsigneTemperature,CEtalonnageEvaporateur,CEtalonnageAmbian)
                    EnregistreParametre = 1
                if (Entrer_clavier =="Ambiant+") and (float(CEtalonnageAmbian) < 10):
                    CEtalonnageAmbian = str(float(CEtalonnageAmbian) + 0.5)
                    MisePage9(Fprincipale, Page9, ConsigneTemperature,CEtalonnageEvaporateur,CEtalonnageAmbian)
                    EnregistreParametre = 1
                if (Entrer_clavier =="Ambiant-") and (float(CEtalonnageAmbian) > -10):
                    CEtalonnageAmbian = str(float(CEtalonnageAmbian) - 0.5)
                    MisePage9(Fprincipale, Page9, ConsigneTemperature,CEtalonnageEvaporateur,CEtalonnageAmbian)
                    EnregistreParametre = 1
                if Entrer_clavier == "DegivrageForce":
                    Insere_Alerte(ID_Machine, "Dégivrage force", DegivrageForce)
                    DureeDegivrageForce = 54000 # environ 3h -> (3*60*60)/sleep(0.2)
                    RetourVeille = 55000
                    Page = 18
                    mPage = "page18"
                    MisePage18(Fprincipale, Page18)
                    
                if Entrer_clavier[:6] == "exploi":
                    if exploi == 0:
                        debut = datetime.now()
                    exploi += 1
                    if exploi > 0:
                        seconde = str(datetime.now() - debut)[5:7]
                    if int(seconde) > 3:
                        exploi = 0
                    else:
                        if exploi == 3:
                            exploi = 0
                            Page = 11
                            mPage = "Page11"
                            MisePage11(Fprincipale, Page11)
# **********************************************************************
# **********************************************************************
                if Entrer_clavier[:6] == "Nvprix":
                    TousPrix = 0
# Mode exploitant -> si click casier nouveau prix alors on affiche la page 7 (nouveau prix)
                    numero = Entrer_clavier[-2:]
                    Page = 7
                    mPage = "Page7"
                    Fprincipale.blit(Page7,(0,0))

# Mode exploitant -> Affecter un prix a tous les casiers                    
                if Entrer_clavier == "AllPrix":
                    TousPrix = 1
                    Page = 7
                    mPage = "Page7"
                    Fprincipale.blit(Page7,(0,0))
# **********************************************************************
# **********************************************************************
                if Entrer_clavier[:6] == "Nvcode":
# Mode exploitant -> si click casier nouveau code alors on affiche la page 8 (nouveau code)   	
                    numero = Entrer_clavier[-2:]
                    Page = 8
                    mPage = "Page8"
                    Fprincipale.blit(Page8,(0,0))
# **********************************************************************
# **********************************************************************
                if (Entrer_clavier[:6] == "Cligne"):
# Mode client (choix casier) -> si click casier alors on selection le casier (voyant clignotant) + buzzer + affichage info page 1
                    numero = int(Entrer_clavier[-2:])
                    if numero == 5:
                        CodeP = ""
                    else:
                        if CodeP == tStatus:
                            I2C_Ecrit_8bits(numero,I2C_Numero, bus)
                            I2C_Ecrit_Tab_8bits([TempoBobine,Plein],I2C_Action, bus)
                            CodeP = "" 
                        else:
                            CodeP += str(numero)
                    if Statut[numero-1] == PrixPlein:
                        Statut[numero-1] = Selectionner
                        I2C_Ecrit_8bits(numero, I2C_Numero, bus)
                        I2C_Ecrit_Tab_8bits([0, Selectionner], I2C_Action, bus)
                        I2C_Ecrit_16bits(BipSelection, I2C_Buzzer, bus)
                        PrixTotal = MisePage1(Fprincipale, Page1, numero, NbCasier, Statut, Prix, PrixTotal, Objet_X, Objet_Y, Objet_L, Objet_H, Offset_x, Offset_y, Taille, Disable) 
# **********************************************************************
# **********************************************************************
                if (Entrer_clavier[:6] == "Annule"):   
# Mode client (choix casier) -> si click casier alors on annule le casier (voyant fixe) + affichage info page 1
                    numero = int(Entrer_clavier[-2:])
                    if numero == 5:
                        CodeP = ""
                    else:
                        if CodeP == tStatus:
                            I2C_Ecrit_8bits(numero,I2C_Numero, bus)
                            I2C_Ecrit_Tab_8bits([TempoBobine,Plein],I2C_Action, bus)
                            CodeP = "" 
                        else:
                            CodeP += str(numero)
                    if Statut[numero-1] == Selectionner:
                        Statut[numero-1] = PrixPlein
                        I2C_Ecrit_8bits(numero, I2C_Numero, bus)
                        I2C_Ecrit_Tab_8bits([0, Plein], I2C_Action, bus)
                        numero = 0-numero
                        PrixTotal = MisePage1(Fprincipale, Page1, numero, NbCasier, Statut, Prix, PrixTotal, Objet_X, Objet_Y, Objet_L, Objet_H, Offset_x, Offset_y, Taille, Disable)
# **********************************************************************
# **********************************************************************
                if (Entrer_clavier[:6] == "ouvcas"):
# Mode exploitant (ouverture) -> si click casier alors on ouvre le casier                   
                    numero = int(Entrer_clavier[-2:]) 
                    I2C_Ecrit_8bits(numero,I2C_Numero, bus)
                    I2C_Ecrit_Tab_8bits([TempoBobine,Selectionner],I2C_Action, bus)
                    I2C_Ecrit_16bits(BipSelection,I2C_Buzzer, bus)
                    Statut[numero-1] = Remplissage
                    sleep(1)
                    EnregistreParametre = 1
                    Insere_Evenement(ID_Machine, "Ouverture casier " + str(numero) + " par exploitant")
                    MisePage3(Fprincipale, Page3, NbCasier, bus, Objet_X, Objet_Y, Objet_L, Objet_H, Taille, Prix, CodeCasier, Statut)
# **********************************************************************
# **********************************************************************
                if (Entrer_clavier == "ouv_tout"):
# Mode exploitant (ouverture) -> ouvrir tout les casiers !!!!!!!!! Pas de touche action !!!!!!!!!!
                    for i in range (1, NbCasier+1):
                        I2C_Ecrit_8bits(i,I2C_Numero, bus)
                        I2C_Ecrit_Tab_8bits([TempoBobine,Selectionner],I2C_Action, bus)
                        Statut[i-1] = Remplissage
                        sleep(1)
                    EnregistreParametre = 1
                    Insere_Evenement(ID_Machine, "Ouverture de tous les casiers par exploitant")
                    MisePage3(Fprincipale, Page3, NbCasier, bus, Objet_X, Objet_Y, Objet_L, Objet_H, Taille, Prix, CodeCasier, Statut)
# **********************************************************************
# **********************************************************************
                if (Entrer_clavier == "rouvre"):
                    bip = 0
                    ProblemeCasier = 0
                    for i in range (0, NbCasier+1):
                        if Statut[i] == Selectionner:
                            bip = 1
                            I2C_Ecrit_8bits(i+1, I2C_Numero, bus)
                            #I2C_Ecrit_Tab_8bits([TempoBobineLong, Selectionner], I2C_Action, bus)
                            I2C_Ecrit_Tab_8bits([TempoBobine, Selectionner], I2C_Action, bus)
                            sleep(1.5)
                            pStatut = I2C_Lit_Tab_8bits(I2C_Etat, 2, bus)
                            if pStatut[0] > 0:
                                ProblemeCasier = 1
                    if bip == 1:
                        I2C_Ecrit_16bits(BipOuverture, I2C_Buzzer, bus)
# **********************************************************************
# **********************************************************************
                if mPage == "Page2":
                    if PrixTotal > 0:
                        PrixTotal = 0
                        for i in range (0,NbCasier):
                            if Statut[i] == Selectionner:
                                Statut[i] = PrixPlein
# Mode client (click/collect) -> gestion du code click/collect
                    if (Entrer_clavier == "0") or (Entrer_clavier == "1") or (Entrer_clavier == "2") or (Entrer_clavier == "3") or (Entrer_clavier == "4") or (Entrer_clavier == "5") or (Entrer_clavier == "6") or(Entrer_clavier == "7") or (Entrer_clavier == "8") or (Entrer_clavier == "9"):
# Saisi du code sur le clavier virtuel
                        CodeClickClient += Entrer_clavier
                        font = pygame.font.Font(None, 70)
                        text_surface1 = font.render(CodeClickClient, True, BLACK)
                        text_rotate1 = pygame.transform.rotate(text_surface1, -90)
                        text_position1 = (700,250)
                        Fprincipale.blit(text_rotate1,text_position1)
                    if Entrer_clavier == "OK":
# Code Saisi -> Ouvrir les casiers comportant le bon code
                        tOuvreCasier = 0
                        ProblemeCasier = 0
                        for i in range (0,NbCasier):
                            if (CodeClickClient == CodeCasier[i]) and (CodeClickClient != ""):
                                Insere_Evenement(ID_Machine, "Ouverture du casier " + str(i+1) + " avec le code " + str(CodeClickClient))
                                I2C_Ecrit_8bits(i+1,I2C_Numero, bus)
                                I2C_Ecrit_Tab_8bits([TempoBobine,Selectionner],I2C_Action, bus)
                                I2C_Ecrit_16bits(BipOuverture,I2C_Buzzer, bus)
                                Statut[i] = Selectionner
                                sleep(1)
                                pStatut = I2C_Lit_Tab_8bits(I2C_Etat, 2, bus)
                                if pStatut[0] > 0:
                                    ProblemeCasier = 1
                                tOuvreCasier = 1
                                
                        if tOuvreCasier == 1:
                            EnregistreParametre = 1
                            CodeClickClient = ""
# Ouvre la page ouverture des casiers pendant 15s                        
                            Page = 12
                            mPage = "Page12"
                        # en 0.5 de seconde (15 / 0.2 = 75)
                            Timeout = 75
                            MisePage12(Fprincipale, Page12)
                            I2C_Ecrit_16bits(1000, I2C_Frein, bus)
                    if (Entrer_clavier == "SUP"):
# Effacer le code saisi
                        CodeClickClient = ""
                        MisePage2(Fprincipale, Page2, bus, NbCasier)
# **********************************************************************
# **********************************************************************
                if mPage == "Page11":
# Mode exploitant -> Code d'entrée dans le menu exploitant                
                    if (Entrer_clavier == "0") or (Entrer_clavier == "1") or (Entrer_clavier == "2") or (Entrer_clavier == "3") or (Entrer_clavier == "4") or (Entrer_clavier == "5") or (Entrer_clavier == "6") or(Entrer_clavier == "7") or (Entrer_clavier == "8") or (Entrer_clavier == "9"): 
# Saisi du code sur le clavier virtuel
                        CodeSaisiExploitant += Entrer_clavier
                        font = pygame.font.Font(None, 70)
                        text_surface1 = font.render(CodeSaisiExploitant[:6], True, BLACK)
                        text_rotate1 = pygame.transform.rotate(text_surface1, -90)
                        text_position1 = (760,290)
                        Fprincipale.blit(text_rotate1,text_position1)
                    if Entrer_clavier == "Enter":
# Code saisi
                        if CodeSaisiExploitant == CodeExploitant:
                            Insere_Alerte(ID_Machine, "Distributeur en mode exploitant", ModeExploitant)
# Code correct -> menu exploitant
                            Page = 3
                            mPage = "Page3"
                            MisePage3(Fprincipale, Page3, NbCasier, bus, Objet_X, Objet_Y, Objet_L, Objet_H, Taille, Prix, CodeCasier, Statut)
                        else:
# Code incorrect -> resaisir le code
                            CodeSaisiExploitant = ""
                            Fprincipale.blit(Page11,(0,0))
# Gestion du groupe froid
                if (Entrer_clavier == "DegivrageForce"):
                    I2C_Ecrit_16bits(1,I2C_Chauffage, bus)
                    
# **********************************************************************
# **********************************************************************
            else:
                Entrer_code = ''
                Entrer_clavier = ''
# Gestion des boutons menus
                oBouton = 0
                for iPage in range (0, NbPage):
                    if Page == iPage:
                        for iBouton in range(0, NbBouton[iPage]):
                            Gestion_Menu(oBouton + iBouton)
                    oBouton = oBouton + NbBouton[iPage]
# Gestion de la page a afficher
                if Entrer_clavier != "":
                    Page = int(Entrer_clavier[4:])
                    mPage = Entrer_clavier
                #print (event.pos[0],event.pos[1])
# Affichage des pages
                if (mPage == "Page0"):
                    DejaResetMDB = 0
                    PrixTotal, CodeSaisiExploitant, Etat, Statut = MisePage0(Fprincipale, Page0, Etat, NbCasier, bus, Statut, CodeCasier)
                if (mPage == "Page1"):
                    if (DejaResetMDB == 0):
                        I2C_Ecrit_16bits(0x55,I2C_ResetMDB, bus)
                        DejaResetMDB = 1
                    PrixTotal = MisePage1(Fprincipale, Page1, "rien", NbCasier, Statut, Prix, PrixTotal, Objet_X, Objet_Y, Objet_L, Objet_H, Offset_x, Offset_y, Taille, Disable)
                if (mPage == "Page2"): 
                    MisePage2(Fprincipale, Page2, bus, NbCasier)
                if (mPage == "Page3"): 
                    MisePage3(Fprincipale, Page3, NbCasier, bus, Objet_X, Objet_Y, Objet_L, Objet_H, Taille, Prix, CodeCasier, Statut)
                if (mPage == "Page4"): 
                    PrixTotal, Statut, Page, mPage, Timeout, Etat = MisePage4(Fprincipale, Page4, bus, PrixTotal, NbCasier, Statut, Page, mPage, Etat, ID_Machine, TemperatureCasier, Prix)
                if (mPage == "Page5"):
                    MisePage5(Fprincipale, bus, Page5, NbCasier, Objet_X, Objet_Y, Objet_L, Objet_H, Offset_x, Offset_y, Taille, Prix, Statut)
                if (mPage == "Page6"):
                    MisePage6(Fprincipale, bus, Page6, NbCasier, Objet_X, Objet_Y, Objet_L, Objet_H, Offset_x, Offset_y, Taille, CodeCasier, Statut)
                #if (mPage == "Page7"):
                    
                #if (mPage == "Page8"):
                    
                if (mPage == "Page9"):
                    MisePage9(Fprincipale, Page9, ConsigneTemperature, CEtalonnageEvaporateur,CEtalonnageAmbian)
                if (mPage == "Page10"):
                    MisePage10(Fprincipale, Page10)
                #if (mPage == "Page11"):

                if (mPage == "Page12"):
                    MisePage12(Fprincipale, Page12)
                if (mPage == "Page13"):
                    MisePage13(Fprincipale, Page13)
                if (mPage == "Page14"):
                    MisePage14(Fprincipale, Page14)
                if (mPage == "Page15"):
                    MisePage15(Fprincipale, Page15)
                if (mPage == "Page16"):
                    MisePage16(Fprincipale, Page16, TelExploitant)
                if (mPage == "Page17"):
                    MisePage17(Fprincipale, Page17)
                if (mPage == "Page18"):
                    MisePage18(Fprincipale, Page18)
                    
# Affiche sur l'écran
        pygame.display.flip()









