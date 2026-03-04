import subprocess
import re
import concurrent.futures
import time

import socket

# === НАСТРОЙКИ НЕ НУЖНЫ ===
# Скрипт сам найдет телефон, сканируя секретный порт WO Mic (8125)
# ========================

def get_local_subnets():
    """Достает все возможные подсети компьютера через ipconfig, чтобы наверняка не пропустить нужную."""
    subnets = set()
    try:
        # Игнорируем кодировку, чтобы работало и на русском, и на английском Windows
        result = subprocess.run('ipconfig', capture_output=True, text=True, errors='ignore')
        
        # Ищем все регулярные IP-адреса в выводе
        ips = re.findall(r'\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b', result.stdout)
        
        for ip in ips:
            # Отбрасываем локальные, широковещательные и маски 255.x.x.x
            if (not ip.startswith('127.') and 
                not ip.startswith('169.254.') and 
                not ip.startswith('255.') and 
                not ip.startswith('0.')):
                    # Оставляем только базовую часть, например '192.168.1' из '192.168.1.5'
                    base = '.'.join(ip.split('.')[:-1])
                    subnets.add(base)
    except Exception as e:
        print(f"[!] Ошибка при поиске подсетей: {e}")
        
    # Если совсем ничего не нашли, вернем дефолт
    if not subnets:
        subnets.add('192.168.0')
        subnets.add('192.168.1')
        
    return list(subnets)

def ping_ip(ip):
    """Тихо пингует один IP для обновления ARP-таблицы компьютера."""
    # Пингуем 1 раз с тайм-аутом 500мс
    subprocess.run(['ping', '-n', '1', '-w', '500', ip], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def scan_network():
    """Отправляет ping-запросы по всем доступным подсетям."""
    subnets = get_local_subnets()
    print(f"[*] Найдены подсети компьютера: {', '.join([s + '.0/24' for s in subnets])}")
    
    ips_to_ping = []
    for subnet in subnets:
        for i in range(1, 255):
            ips_to_ping.append(f"{subnet}.{i}")

    print(f"[*] Прощупываем {len(ips_to_ping)} адресов. Пожалуйста, подождите (около 3-5 сек)...")
    
    # Быстрый пинг всех IP в 200 потоков (чтобы быстро обработать сразу несколько подсетей)
    with concurrent.futures.ThreadPoolExecutor(max_workers=200) as executor:
        executor.map(ping_ip, ips_to_ping)

def check_womic_port(ip):
    """Шустро проверяет, открыт ли порт 8125 на данном IP."""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.3)
        if s.connect_ex((ip, 8125)) == 0:
            return ip
    except:
        pass
    finally:
        s.close()
    return None

def find_phone_by_port():
    """Сканирует ARP-таблицу (которую мы уже заполнили пингами) на наличие открытого порта 8125."""
    ips = set()
    try:
        result = subprocess.run(['arp', '-a'], capture_output=True, text=True, encoding='cp866')
        for line in result.stdout.split('\n'):
            parts = line.split()
            if len(parts) >= 1 and parts[0].count('.') == 3:
                # Отсеиваем ненужные
                if not parts[0].startswith('224.') and not parts[0].startswith('255.'):
                    ips.add(parts[0])
    except Exception as e:
        print(f"[!] Ошибка при выполнении arp: {e}")
        return None

    # Проверяем все найденные IP
    with concurrent.futures.ThreadPoolExecutor(max_workers=50) as executor:
        for ip in executor.map(check_womic_port, ips):
            if ip:
                return ip
    return None

def main():
    print("=== Умный поиск телефона (WO Mic) ===")
    print("[*] Определяем ваши сети...")
    
    start_time = time.time()
    scan_network()
    
    print("[*] Ищем устройство с запущенным WO Mic (проверка порта 8125)...")
    ip = find_phone_by_port()
    
    if ip:
        print(f"\n[+] ТЕЛЕФОН НАЙДЕН!")
        print(f"[+] IP-адрес: {ip}")
        print(f"Поиск занял: {round(time.time() - start_time, 1)} сек.")
        
        # === АВТОМАТИЗАЦИЯ WO MIC ===
        womic_path = r"C:\Users\zakur\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\WO Mic Client\WO Mic Client.lnk"
        import os, sys
        if os.path.exists(womic_path):
            print("\n[*] Подготавливаем авто-подключение...")
            try:
                import pywinauto
            except ImportError:
                print("[*] Скачиваем библиотеку автоматизации (это займет 10 сек, только один раз)...")
                subprocess.check_call([sys.executable, "-m", "pip", "install", "pywinauto"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                import pywinauto
                
            from pywinauto.application import Application
            from pywinauto.keyboard import send_keys
            
            print("[*] Захватываем управление WO Mic Client...")
            os.startfile(womic_path)
            time.sleep(1.5) # Даем приложению открыться
            
            try:
                # Находим окно. `found_index=0` чтобы избежать ошибки, если у WO Mic есть фоновое трей-окно
                app = Application().connect(title="WO Mic Client", timeout=5, found_index=0)
                main_win = app.window(title="WO Mic Client", found_index=0)
                main_win.set_focus()
                
                # Вызываем меню Connection -> Connect...
                main_win.menu_select("Connection->Connect...")
                
                # Ждем окно Connect
                connect_dlg = app.window(title="Connect")
                connect_dlg.wait('ready', timeout=5)
                
                # Идеально точное нажатие кнопок:
                # Выбираем Wi-Fi
                connect_dlg.child_window(title="&Wi-Fi", class_name="Button").click()
                time.sleep(0.1)
                
                # Вбиваем IP в единственное текстовое поле
                ip_box = connect_dlg.child_window(class_name="Edit")
                ip_box.set_edit_text(ip)
                time.sleep(0.1)
                
                # Нажимаем OK
                connect_dlg.child_window(title="&OK", class_name="Button").click()
                
                # Сворачиваем главное окно, чтобы не мешало
                time.sleep(0.5)
                main_win.minimize()
                
                print("==================================================")
                print("=> МАГИЯ СВЕРШИЛАСЬ! Микрофон подключен автоматически!")
                print("==================================================")
            except Exception as e:
                print(f"[!] Автоматическое нажатие не сработало. Причина: {e}")
        time.sleep(2) # Даем пользователю прочитать сообщение об успехе перед закрытием консоли
    else:
        print("\n[-] Телефон с запущенным WO Mic не найден в вашей сети.")
        print("Возможные причины:")
        print("1. В приложении WO Mic на телефоне не нажата кнопка Play (Сервер не запущен).")
        print("2. Телефон и компьютер находятся в разных, изолированных Wi-Fi сетях.")
        print("3. Брандмауэр Windows (Антивирус) блокирует поиск по сети (порт 8125).")
        input("\nНажмите Enter, чтобы закрыть окно...")

if __name__ == '__main__':
    main()
