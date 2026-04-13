#!/usr/bin/python3
# -*-coding: UTF-8 -*-
#********************************************************************
# FileName: MisePage9.py     
#      
# Date:            22/04/2025
# Company:         RHEA Electronique
# Author           Date                 Comment         Version
# PG               22/04/2025           Original        1.00.00
# ********************************************************************
import pygame

BLACK = (0,0,0)

#*****************************************************************************
#*****************************************************************************
# Mise a jour de la page 9, page groupe froid par l'exploitant
#*****************************************************************************
#*****************************************************************************
def MisePage9(Fprincipale, Page9, ConsigneTemperature, CEtalonnageEvaporateur, CEtalonnageAmbian):
    Fprincipale.blit(Page9,(0,0))
    # Afficher la consigne
    font = pygame.font.Font(None, 40)
    text = str(ConsigneTemperature) + "°C"
    text_surface1 = font.render(text, True, BLACK)
    text_rotate1 = pygame.transform.rotate(text_surface1, -90) 
    text_position1 = (786,420)
    Fprincipale.blit(text_rotate1,text_position1)
    text2 = str(CEtalonnageEvaporateur) + "°C"
    text_surface2 = font.render(text2, True, BLACK)
    text_rotate2 = pygame.transform.rotate(text_surface2, -90) 
    text_position2 = (404,412)
    Fprincipale.blit(text_rotate2,text_position2)
    text3 = str(CEtalonnageAmbian) + "°C"
    text_surface3 = font.render(text3, True, BLACK)
    text_rotate3 = pygame.transform.rotate(text_surface3, -90) 
    text_position3 = (184,410)
    Fprincipale.blit(text_rotate3,text_position3)
