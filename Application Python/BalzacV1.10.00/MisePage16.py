#!/usr/bin/python3
# -*-coding: UTF-8 -*-
#********************************************************************
# FileName: MisePage12.py     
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
# Mise a jour de la page 16, page machine probleme
#*****************************************************************************
#*****************************************************************************
def MisePage16(Fprincipale, Page16, numero):
    Fprincipale.blit(Page16,(0,0))

    font = pygame.font.Font(None, 40)
    text_surface1 = font.render(numero, True, BLACK)
    text_rotate1 = pygame.transform.rotate(text_surface1, -90) 
    text_position1 = (420,365)
    Fprincipale.blit(text_rotate1, text_position1)
