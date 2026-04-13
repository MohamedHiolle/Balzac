#!/usr/bin/python3
# -*-coding: UTF-8 -*-
#********************************************************************
# FileName: MisePage4.py     
#      
# Date:            22/04/2025
# Company:         RHEA Electronique
# Author           Date                 Comment         Version
# PG               22/04/2025           Original        1.00.00
# MB               18/03/2026                           V1.07.00.02
# ********************************************************************
from time import sleep
from Fonction_I2C import I2C_Ecrit_8bits, I2C_Ecrit_Tab_8bits, I2C_Ecrit_16bits, I2C_Voyant_NbCasier, I2C_Lit_8bits
import pygame
from SQL import Insere_Evenement, Insere_Historique

# Variable pour les couleurs des casiers l'offset de position + taille
Offset_x = 20
Offset_y = 55
Offset_L = -20
Offset_H = -10
GREEN = (0,255,0)
GREY = (200,200,200)
WHITE = (255,255,255)
BLACK = (0,0,0)

I2C_cmdPaiement = 13
I2C_Buzzer = 16
I2C_Numero = 42
I2C_Action = 43
I2C_Etat = 44
I2C_Prix = 45
I2C_Produit = 46
I2C_EtatVente = 47
I2C_FlagMDB = 48
I2C_Frein = 7
IDproduit = 0

# Constante
Vide = 0
Plein = 1
Selectionner = 2
TempoBobine = 20
BipSelection = 50
BipOuverture = 200
RAZ_EtatVente = 0
PayementAutorise = 9
PayementNonAutorise = 10
DemandePayement = 1
VenteApprouver = 2
VenteAnnuler = 5

#*****************************************************************************
#*****************************************************************************
# Mise a jour de la page 4, page terminal de payement
#*****************************************************************************
#*****************************************************************************

def MisePage4(Fprincipale, Page4, bus, PrixTotal, NbCasier, Statut, Page, mPage, Etat, ID_Machine, Temp, Prix):
    Timeout = 0
    Fprincipale.blit(Page4,(0,0))
    text = str(PrixTotal) + "0€"
    font = pygame.font.Font(None, 60)
    text_surface1 = font.render(text, True, BLACK)
    text_rotate1 = pygame.transform.rotate(text_surface1, -90) 
    text_position1 = (535,440)
    Fprincipale.blit(text_rotate1, text_position1)
# Affiche sur l'écran
    pygame.display.flip()
# Interroger la banque par MDB (I2C microchip)
    Payement = DemandePayement
    #MDB
    I2C_Ecrit_16bits(round(PrixTotal*100), I2C_Prix, bus)
    IDproduit = 0
    I2C_Ecrit_16bits(IDproduit, I2C_Produit, bus)
    I2C_Ecrit_8bits(RAZ_EtatVente, I2C_EtatVente, bus)
    I2C_Ecrit_8bits(Payement, I2C_cmdPaiement, bus)
    I2C_Ecrit_16bits(1, I2C_FlagMDB, bus)    
# Attendre la réponse
    Timeout = 0
    while (Payement != PayementAutorise) and (Payement != PayementNonAutorise):
        sleep(0.5)
        Payement = I2C_Lit_8bits(I2C_EtatVente, bus)
        Timeout +=1
        if Timeout > 200:
            Payement = PayementNonAutorise
            break
    #Payement = PayementAutorise
    #Payement = PayementNonAutorise
# Payement autorisée -> ouvrir les casiers
    if Payement == PayementAutorise:
        bip = 0
        for i in range (0, NbCasier+1):
            if Statut[i] == Selectionner:
                bip = 1
                I2C_Ecrit_8bits(i+1, I2C_Numero, bus)
                I2C_Ecrit_Tab_8bits([TempoBobine, Selectionner], I2C_Action, bus)
                Insere_Historique(ID_Machine, str(i+1), str(Prix[i]), "0", Temp)
                sleep(0.3)
        if bip == 1:
            I2C_Ecrit_16bits(BipOuverture, I2C_Buzzer, bus)
# Casier ouvert -> Valider le payement
            #MDB
            #I2C_Ecrit_8bits(Payement, I2C_EtatVente, bus)
# Géré par le PIC
            #Payement = VenteApprouver
            #I2C_Ecrit_8bits(Payement, I2C_cmdPaiement, bus)
            I2C_Ecrit_16bits(1000, I2C_Frein, bus)
            I2C_Ecrit_16bits(1, I2C_FlagMDB, bus)
# Ouvre la page ouverture des casiers pendant 15s                        
            Page = 12
            mPage = "Page12"
            # en 0.5 de seconde (15 / 0.5 = 30)
            Timeout = 80
        PrixTotal = 0.0
    elif Payement == PayementNonAutorise:
# Payement non autorisée ou timeout -> annulé (afficher un message), déselectionner les casiers, le PrixTotal et voyants
        Payement = VenteAnnuler
        #I2C_Ecrit_8bits(Payement,I2C_cmdPaiement,bus)
        #I2C_Ecrit_16bits(1,I2C_FlagMDB,bus)
        
        #MDB
        Insere_Evenement(ID_Machine, "Vente annulee par le TPE")
        for i in range (0, NbCasier+1):
            if Statut[i] == Selectionner:
                Statut[i] = Plein
                Etat[i] = 0
        PrixTotal = 0.0
        Page = 0
        mPage = "Page0"
        Timeout = 1
    return PrixTotal, Statut, Page, mPage, Timeout, Etat
    
