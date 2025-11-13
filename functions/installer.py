import socket
import os
import pathlib
import time
from pathlib import Path
import subprocess
import platform
from concurrent.futures import ThreadPoolExecutor

def main_install():
    print("Installer TRCK process...")

    # Определение корневой директории
    if os.path.exists("/storage/emulated/0/"): 
        place = "/storage/emulated/0/"
    elif os.path.exists("/home/"):
        place = "/home/"
        files_dir = os.listdir(place)
        files_dir.sort()
        for files_list in files_dir:
            user_linux = files_list
        place = f"/home/{user_linux}/"
        print(place)
            
            
    elif os.path.exists("C:/Windows"):
        place = "C:/"
    else:
        place = "./"  # fallback на текущую директорию

    print("Creating a home directory...")

    # Создание основной директории
    base_dir = Path(place) / "home" / "trck"
    exists = base_dir.exists()

    if not exists:
        print("Created /home/trck")
        
        # Создание поддиректорий
        (base_dir / "config").mkdir(parents=True, exist_ok=True)
        (base_dir / "log").mkdir(parents=True, exist_ok=True)
        (base_dir / "user_log").mkdir(parents=True, exist_ok=True)
        (base_dir / "scripts").mkdir(parents=True, exist_ok=True)
        
        # Создание файлов
        (base_dir / "config" / "astart.conf").touch(exist_ok=True)
        (base_dir / "log" / "terminal.log").touch(exist_ok=True)
        (base_dir / "user_log" / "user.log").touch(exist_ok=True)
        
        print("Directory structure created successfully!")
    else:
        print("Directory already exists.")
        
if __name__ == "__main__":
    main_install()