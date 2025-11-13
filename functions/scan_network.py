import socket
import subprocess
import platform
from concurrent.futures import ThreadPoolExecutor
import time

def get_local_ip():
    """Получает локальный IP адрес устройства"""
    try:
        # Создаем временное соединение чтобы узнать свой IP
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        local_ip = s.getsockname()[0]
        s.close()
        return local_ip
    except:
        return "192.168.1.1"  # Дефолтный IP если не получилось определить

def ping_host(ip):
    """Пингует хост и возвращает результат"""
    try:
        # Параметры ping в зависимости от ОС
        param = "-n 1 -w 1000" if platform.system().lower() == "windows" else "-c 1 -W 1"
        
        command = f"ping {param} {ip}"
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        
        return ip if result.returncode == 0 else None
    except:
        return None

def scan_network(base_ip):
    """Сканирует сеть на наличие активных устройств"""
    active_devices = []
    
    print(f"Сканируем сеть: {base_ip}.*")
    print("Это может занять несколько секунд...\n")
    
    # Генерируем список IP для сканирования
    ip_list = [f"{base_ip.rsplit('.', 1)[0]}.{i}" for i in range(1, 255)]
    
    # Используем многопоточность для ускорения сканирования
    with ThreadPoolExecutor(max_workers=20) as executor:
        results = executor.map(ping_host, ip_list)
        
        for ip in results:
            if ip:
                active_devices.append(ip)
                print(f"✓ Найдено устройство: {ip}")
    
    return active_devices

def get_device_info(ip):
    """Пытается получить информацию об устройстве по IP"""
    try:
        # Попытка получить hostname
        hostname = socket.gethostbyaddr(ip)[0]
    except:
        hostname = "Неизвестно"
    
    return hostname

def main():
    print("🔍 Wi-Fi Сканер устройств")
    print("=" * 30)
    
    try:
        # Получаем локальный IP
        local_ip = get_local_ip()
        print(f"Ваш IP: {local_ip}")
        
        # Определяем базовый IP сети (первые 3 октета)
        base_ip = ".".join(local_ip.split(".")[:3])
        
        # Сканируем сеть
        start_time = time.time()
        devices = scan_network(base_ip)
        scan_time = time.time() - start_time
        
        print("\n" + "=" * 30)
        print("📊 РЕЗУЛЬТАТЫ СКАНИРОВАНИЯ:")
        print("=" * 30)
        
        if devices:
            print(f"Найдено устройств: {len(devices)}")
            print("\nСписок активных устройств:")
            
            for i, ip in enumerate(devices, 1):
                hostname = get_device_info(ip)
                status = " (Этот телефон)" if ip == local_ip else ""
                print(f"{i}. {ip} - {hostname}{status}")
        else:
            print("❌ Устройства не найдены")
        
        print(f"\nВремя сканирования: {scan_time:.2f} секунд")
        
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        print("Проверьте подключение к Wi-Fi")

if __name__ == "__main__":
    main()