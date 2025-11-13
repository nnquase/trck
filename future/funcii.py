import socket
import os
import pathlib
import time
from pathlib import Path
import subprocess
import platform
from concurrent.futures import ThreadPoolExecutor

# Основные переменные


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
    """Создает файл в текущей директории"""
    try:
        file_path = Path(place) / nof  # путь к файлу
        file_path.touch(exist_ok=True)  # создание файла
        print(f"File created: {file_path}")  # подтверждение
        with Path("/storage/emulmated/0/home/trck/log/terminal.log").open('a', encoding='utf-8') as f:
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
            print(f"Перешел в: {place}")  # подтверждение
        else:
            print(f"Ошибка: Директория '{new_path}' не существует")  # ошибка
    except Exception as e:
        print(f"Ошибка: {e}")  # обработка исключений
    