import requests
import os
import shutil
from time import sleep
from Fonction_I2C import I2C_Ecrit_8bits
from smbus import SMBus

exit()

headers = {'User-Agent': 'Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:102.0)'}
path_version = "/home/pi/BalzacV1/"
path_copy = "/home/pi/BalzacV1/"

I2C_Alim = 12

def get_latest_version_info():
    try:
        response = requests.get("https://suivi-ledistrib.fr/Version/version.json", headers=headers)
        if response.status_code == 200:
            return response.json()
        else:
            print ("Erreur http: ", response.status_code)
            
    except Exception as e:
        print("Erreur lors de la récupération des infos de mise à jour: ", e)
        return None

def update_program(fichier_path):
    try:
        print ("Nom de fichier: ", fichier_path)
        # Téléchargement
        response = requests.get("http://suivi-ledistrib.fr/Version/" + fichier_path, headers=headers)
        fs = open(path_copy + fichier_path, "w")
        fs.write(response.text)
        fs.close()
        print("Mise à jour téléchargée...")
        
    except Exception as e:
        print("Erreur lors de la mise à jour: ", e)

sleep(60)
bus = SMBus(2)
while (1):
# Lit la version en cours
    fs = open(path_version + "version.txt", "r")
    VERSION_LOCALE = fs.readline()
    fs.close()
    print ("Version en cours: ", VERSION_LOCALE)
    reboot = "non"
# Lit la version sur le serveur
    infos = get_latest_version_info()
    if infos:
        reboot = infos['reboot']
        print ("reboot: ", reboot)
        nouvelle_version = infos['version']
        if nouvelle_version != VERSION_LOCALE:
            print("Nouvelle version disponible: ", nouvelle_version)
            update_program(infos['fichier'])
            fs = open(path_version + "version.txt", "w")
            fs.write(nouvelle_version)
            fs.close()
            if reboot == "oui":
                I2C_Ecrit_8bits(0, I2C_Alim, bus)
                sleep(5)
                os.system('echo 80 | sudo reboot')
        else:
            print("Le programme est à jour.")
    sleep(43200)


