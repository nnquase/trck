import socket
import os
import pathlib
import time
from pathlib import Path
import subprocess
import platform
from concurrent.futures import ThreadPoolExecutor
from functions import scan_network
from functions import installer



pass_check = False
# Основные переменные
version_pr = "0.1.0"  # версия программы
def login_system():
    global user
    global pass_check
    global pass_root
    user = input("Write your user : ")
    if not user :
        user = "default"
        
    while pass_check == False:
        pass_root = str(input("password : "))
        if not pass_root :
            print("password is none")

        elif " " in pass_root:
            print("Password have a space")        
        else:
            pass_check = True

working = True  # флаг работы программы\
def home_directory():
    global place 
    global n_place
    global home_place
    if os.path.exists("/storage/emulated/0/"): 
        place = "/storage/emulated/0/"
        home_place = place
    elif os.path.exists("/home/"):
        place = "/home/"
        files_dir = os.listdir(place)
        files_dir.sort()
        for files_list in files_dir:
            user_linux = files_list
        place = f"/home/{user_linux}/"
        home_place = place
    elif os.path.exists("C:/Windows"):
        place = "C:/"
        home_place = place
    else:
        place = "./"  # fallback на текущую директорию
    n_place = place
    

def neofetch():
    """Показывает информацию о системе"""
    nf = f"""    version of programm :                 {version_pr}
    user : {user} password : {pass_root}
    """
    print(nf)

def get_local_ip():
    """Получает локальный IP адрес устройства"""
    try:
        # Создаем временное соединение чтобы узнать свой IP
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        local_ip = s.getsockname()[0]
        print(local_ip)
        s.close()
        return local_ip
    except:
        return "192.168.1.1"
            
def calc():
    """Калькулятор: ввод двух чисел и оператора"""
    a = int(input())  # первое число
    s = input()  # оператор + - * /
    b = int(input())  # второе число
    
    if s == "+":  # сложение
        print(a + b)
    elif s == "/":  # деление
        print(a / b)
    elif s == "-":  # вычитание
        print(a - b)
    elif s == "*":  # умножение
        print(a * b)
    else:  # неизвестный оператор
        print("bebebeb")
        

def touch(nof):
    global home_place
    """Создает файл в текущей директории"""
    try:
        file_path = Path(place) / nof  # путь к файлу
        file_path.touch(exist_ok=True)  # создание файла
        print(f"File created: {file_path}")  # подтверждение
        with Path("{place}/home/trck/log/terminal.log").open('a', encoding='utf-8') as f:
            f.write(f"{user} file created {file_path}{nof}\n")  # ИСПРАВЛЕННЫЙ ОТСТУП
    except Exception as e:
        print(f"Error creating file: {e}")  # ошибка
                
def cd(new_path):
    """Смена текущей директории"""
    global place
    try:
        target_path = Path(new_path).expanduser().resolve()  # нормализация пути
        
        if target_path.exists() and target_path.is_dir():  # проверка директории
            place = str(target_path)  # обновление пути
            print(f"Перешел в:{place}")  
        else:
            print(f"Ошибка: Директория '{new_path}' не существует")  # ошибка
    except Exception as e:
        print(f"Ошибка: {e}")  # обработка исключений
    
 # Главный цикл программы




login_system()
home_directory()
    
while working == True:    
    print(place)
    command_input = input(f"{user}@{pass_root} > ").strip()  # ввод команды
        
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
        
    elif command == "scan_network":
        scan_network.main()   
    elif command == "install":
        installer.main_install() 
    else:  # неизвестная команда
        print("Unknown command. Type 'help' for available commands.")
      

      