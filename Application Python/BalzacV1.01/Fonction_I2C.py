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
from time import sleep

I2C_Voyant = 35
I2C_Voyant1 = 36
I2C_Voyant2 = 37

#*****************************************************************************
#*****************************************************************************
# Section : Ecrit I2C en 16 bits
#*****************************************************************************
#*****************************************************************************
def I2C_Ecrit_16bits(Valeur, ID, bus):
    error = 1
    Valeur_H = int(Valeur/256)
    Valeur_L = Valeur - (Valeur_H * 256)
    try:
        bus.write_i2c_block_data(0x55, 128+ID, [Valeur_L, Valeur_H,])
        error = 0
    except IOError:
        print ("Error I2C, écriture 16 bits")
        pass
    sleep(0.02)
    if error == 1:
        try:
            bus.write_i2c_block_data(0x55, 128+ID, [Valeur_L, Valeur_H,])
            print ("Deuxième écriture OK")
        except IOError:
            print ("Error I2C, deuxième écriture 16 bits")
            pass
        sleep(0.02)
        

#*****************************************************************************
# Section : Lit I2C en 16 bits
#*****************************************************************************
#*****************************************************************************
def I2C_Lit_16bits(ID, bus):
    error = 1
    try:
        data = bus.read_i2c_block_data(0x55, ID, 2)
        data = int(data[0]*256 + data[1])
        error = 0
    except IOError:
        print ("Error I2C, lecture 16 bits")
        pass
    sleep(0.02)
    if error == 1:
        try:
            data = bus.read_i2c_block_data(0x55, ID, 2)
            data = int(data[0]*256 + data[1])
            print ("Deuxième lecture OK")
        except IOError:
            print ("Error I2C, deuxième lecture 16 bits")
        pass
        sleep(0.02)
        
    return data

#*****************************************************************************
#*****************************************************************************
# Section : Ecrit I2C en 8 bits
#*****************************************************************************
#*****************************************************************************
def I2C_Ecrit_8bits(Valeur, ID, bus):
    error = 1
    try:
        bus.write_byte_data(0x55, 128+ID, Valeur)
        error = 0
    except IOError:
        print ("Error I2C, écriture 8 bits")
        pass
    sleep(0.02)
    if error == 1:
        try:
            bus.write_byte_data(0x55, 128+ID, Valeur)
            print ("Deuxième écriture OK")
        except IOError:
            print ("Error I2C, deuxième écriture 8 bits")
        pass
        sleep(0.02)
        

#*****************************************************************************
#*****************************************************************************
# Section : Ecrit I2C en 8 bits
#*****************************************************************************
#*****************************************************************************
def I2C_Ecrit_Tab_8bits(Valeur, ID, bus):
    error = 1
    try:
        bus.write_i2c_block_data(0x55, 128+ID, Valeur)
        error = 0
    except IOError:
        print ("Error I2C, écriture tab 8 bits")
        pass
    sleep(0.02)
    if error == 1:
        try:
            bus.write_i2c_block_data(0x55, 128+ID, Valeur)
            print ("Deuxième écriture OK")
        except IOError:
            print ("Error I2C, deuxième écriture tab 8 bits")
            pass
        sleep(0.02)
        

#*****************************************************************************
# Section : Lit I2C en 8 bits
#*****************************************************************************
#*****************************************************************************
def I2C_Lit_8bits(ID, bus):
    error = 1
    try:
        data = bus.read_byte_data(0x55, ID)
        error = 0
    except IOError:
        data = "error"
        print ("Error I2C, lecture 8 bits")
        pass
    sleep(0.02)
    if error == 1:
        try:
            data = bus.read_byte_data(0x55, ID)
            print ("Deuxième lecture OK")
        except IOError:
            data = "error"
            print ("Error I2C, deuxième lecture 8 bits")
            pass
        sleep(0.02)
        
    return data

#*****************************************************************************
# Section : Lit I2C en 8 bits
#*****************************************************************************
#*****************************************************************************
def I2C_Lit_Tab_8bits(ID, Nb, bus):
    error = 1
    try:
        data = bus.read_i2c_block_data(0x55, ID, Nb)
        error = 0
    except IOError:
        data = "error"
        print ("Error I2C, lecture 8 bits")
        pass
    sleep(0.02)
    if error == 1:
        try:
            data = bus.read_i2c_block_data(0x55, ID, Nb)
            print ("Deuxième lecture OK")
        except IOError:
            data = "error"
            print ("Error I2C, deuxième lecture 8 bits")
            pass
        sleep(0.02)
        
    return data

#*****************************************************************************
#*****************************************************************************
# Envoi les I2C_Voyant en fonction du nombre de casier 
#*****************************************************************************
#*****************************************************************************
def I2C_Voyant_NbCasier(NbCasier, Statut, bus):
    Statut1 = Statut[0:17]
    Statut2 = Statut[17:34]
    Statut3 = Statut[34:51]
    I2C_Ecrit_Tab_8bits(Statut1,I2C_Voyant, bus)
    if NbCasier > 17:
        I2C_Ecrit_Tab_8bits(Statut2,I2C_Voyant1, bus)
    if NbCasier > 34:
        I2C_Ecrit_Tab_8bits(Statut3,I2C_Voyant2, bus)


