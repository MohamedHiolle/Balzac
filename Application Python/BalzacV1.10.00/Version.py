import requests, socket
import os
import shutil
from time import sleep
from Fonction_I2C import I2C_Ecrit_8bits
from smbus import SMBus
from SQL import Statut_info, Update_Upgrade, Update_Reboot
from Fonction import Lit_Config

headers = {'User-Agent': 'Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:102.0)'}
path_copy = "/home/pi/BalzacV1/"

I2C_Alim = 12
reboot = 0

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
#****************************************************************************
# lit le statut dans la base
#*****************************************************************************
#*****************************************************************************
def MiseAjour_Fichier(vID_Machine):
    global reboot
    rep = Statut_info(vID_Machine)
# reponse 1;1;2025/01/01;12:35;1;1 <- upgrade
    if rep:
# upgrader la version ?
        if rep[23:24] == "1":
            reboot = rep[25:26]
# Charge le fichier upgrade
            try:
                response = requests.get("https://suivi-ledistrib.fr/Version/Upgrade.txt", headers=headers)
                if response.status_code == 200:
                    fs = open(path_copy + "Upgrade.txt", "w")
                    fs.write(response.text)
                    fs.close()
                    Update_Upgrade(vID_Machine)
                    return True
                else:
                    print ("Erreur http: ", response.status_code)
            except Exception as e:
                print("Erreur lors de la récupération des infos de mise à jour: ", e)
    return False


def update_program(fichier_path):
    try:
        print ("Nom de fichier: ", fichier_path)
        # Téléchargement
        response = requests.get("http://suivi-ledistrib.fr/Version/" + fichier_path, headers=headers)
        fs = open(path_copy + fichier_path, "w")
        fs.write(response.text)
        fs.close()
        
    except Exception as e:
        print("Erreur lors de la mise à jour: ", e)

sleep(20)
#sleep(2)
bus = SMBus(2)
# Lit le fichier de configuration de la machine
try:
    FichierMenu, FichierAction, CodeExploitant, TelExploitant, AlerteMini, AlerteMaxi, Hysteresis, ID_Machine, Periode, Froid = Lit_Config()
except:
    ID_Machine = "BALZAC0001"

while (1):
    if not internet_ok():
        print ("Pas internet !!!")
        sleep(120)
    else:
        if MiseAjour_Fichier(ID_Machine) == True:
            with open(path_copy + "Upgrade.txt","r") as liste:
                for ligne in liste:
                    update_program(ligne.strip())

            print("Mise à jour terminée...")
        else:
            print ("Pas de mise à jour...")
        if (reboot == "1"):
            Update_Reboot(ID_Machine)
            print ("reboot en cours...")
            I2C_Ecrit_8bits(0, I2C_Alim, bus)
            sleep(5)
            os.system('echo 80 | sudo reboot')
        sleep(43200)


