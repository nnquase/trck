import socket
import os
import pathlib
import time
from pathlib import Path
import subprocess
import platform
from concurrent.futures import ThreadPoolExecutor
from functions import funcii
from functions.funcii import neofetch
from functions.funcii import cd
from functions.funcii import touch
from functions.funcii import calc
from functions.funcii import get_local_ip




version_pr = "0.1.0"  # версия программы
user = input("Write your user : ")  # имя пользователя
pass_root = input("password : ")  # пароль
print(pass_root)  # показ пароля
working = True  # флаг работы программы
if os.path.exists("/storage/emulated/0/"):
	place = "/storage/emulated/0/" 
elif os.path.exists("/home/"):
	place = "/home/"
elif os.path.exists("C:/Windows"):
	place = "C:/"
n_place = place

# Главный цикл программы

while working == True:
    command_input = input(f"{place} > ").strip()  # ввод команды
    
    parts = command_input.split()  # разделение на части
    if not parts:
        continue
            
    command = parts[0]  # команда
    args = parts[1:] if len(parts) > 1 else []  # аргументы
        
    if command == "exit":  # выход
        working = False
        print("End of work")
    elif command == "help":  # помощь
        print("test")
    elif command == "touch":  # создание файла
        if args:
            touch(args[0])
        else:
                print("Error: Please specify filename")
                
    elif command == "neofetch":  # информация системы
        neofetch()
    elif command == "calc":  # калькулятор
        calc()
    elif command == "cd":  # смена директории
        if args:
            cd(args[0])
        else:
            cd(Path.home())
                
    elif command == "dir":
            
        if os.access(place , os.R_OK):
            files_dir = os.listdir(place)
            files_dir.sort()
            for files_list in files_dir:
                print(files_list)
            else:
                print("No permission")
    elif command == "ip":
        get_local_ip()
        
    else:  # неизвестная команда
        print("Unknown command. Type 'help' for available commands.")
