#!/usr/bin/python3
# -*-coding: UTF-8 -*-
#********************************************************************
# FileName: MisePage0.py     
#      
# Date:            22/04/2025
# Company:         RHEA Electronique
# Author           Date                 Comment         Version
# PG               22/04/2025           Original        1.00.00
# ********************************************************************
from Fonction_I2C import I2C_Ecrit_Tab_8bits

I2C_Voyant = 35
I2C_Voyant1 = 36
I2C_Voyant2 = 37

#*****************************************************************************
#*****************************************************************************
# Mise a jour de la page 2, page click/collecte
#*****************************************************************************
#*****************************************************************************
def MisePage2(Fprincipale, Page2, bus, NbCasier):
    Fprincipale.blit(Page2,(0,0))
    Var = [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
    I2C_Ecrit_Tab_8bits(Var, I2C_Voyant, bus)
    if NbCasier > 17:
        I2C_Ecrit_Tab_8bits(Var, I2C_Voyant1, bus)
    if NbCasier > 34:
        I2C_Ecrit_Tab_8bits(Var, I2C_Voyant2, bus)
