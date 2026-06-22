#!/usr/bin/python3
import os
import sys
import getpass
# import ssh
Banner = """
      ::::::::  ::::    ::: :::     :::   :::          :::::::::      ::: ::::::::::: ::::::::
     :+:    :+: :+:+:   :+: :+:     :+:   :+:          :+:    :+:   :+: :+:   :+:    :+:    :+:
     +:+    +:+ :+:+:+  +:+ +:+      +:+ +:+           +:+    +:+  +:+   +:+  +:+    +:+
     +#+    +:+ +#+ +:+ +#+ +#+       +#++:            +#++:++#:  +#++:++#++: +#+    +#++:++#++
     +#+    +#+ +#+  +#+#+# +#+        +#+             +#+    +#+ +#+     +#+ +#+           +#+
     #+#    #+# #+#   #+#+# #+#        #+#             #+#    #+# #+#     #+# #+#    #+#    #+#        
      ########  ###    #### ########## ###             ###    ### ###     ### ###     ######## 

  Created By :
    [*] Pedo Hunter [*]
    Inspired By :
    [*] Cosmoium CS [*]
    Note *If using windows please self Delete it* 

"""
menu = """
 

    Remote Access Tool:
        attach XXX.rat to connect to target
    
    example :

        python3 C2.py -t 192.168.1.20
        python3 C2.py -f file.rat
"""
option_menu = """
    [*] select the number to load payload 
    Payloads 
        [0] => Remote Access 
        [1] => Read Configuration Files

"""
username = getpass.getuser()
header  = f"{username}@OnlyRat: "

# get arguments 
def parser():
    pass

def read_config(config_file):
# -> file pattern 
#IP 
#password
#working directory

    file = {} 

    read = open(config_file, "r").readlines()
    file["ip"] =  read[0].strip()
    file["password"] = read[1].strip()
    file["wd"] = read[2].strip() 
    return file

#make it better in future 
def os_detection():
    if os.name == 'nt':
        return "Windows"
    elif os.name == "posix":
        return "Linux"



#command line interface 
def cli(arguments):
    print(Banner)
    if arguments:
        print(option_menu)
    try:
        file = read_config(sys.argv[1])
    except FileNotFoundError:
        print("[!!] You Got No Mail [!!]")
        sys.exit()
        
        option = input(f"{header}")
        if option == "0":
            connect()
        
    else:
        print(menu)

    

#def connect rat to targt
def connect():
   
    file = read_config(sys.argv[1])
    ipv4 = file.get("ip")
    passw = file.get("password")
    wd = file.get("wd")

    # remotely connect
    if ipv4 == "127.0.0.1":
        os.system(f"sshpass -p \"{passw}\" ssh name@{ipv4} -p 2222 ")
    else:
        os.system(f"sshpass -p \"{passw}\" ssh name@{ipv4}")

# main code 
def main():
    try:
        sys.argv[1] 
    except:
        arg_exist = False
    else:
        arg_exist = True
# Run   Command Line Intrface
    cli(arg_exist)

if __name__ == "__main__":
    main()

