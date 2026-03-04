# 🎙️ WO Mic Smart Connect

[![English](https://img.shields.io/badge/Language-English-blue)](#english-version)
[![Русский](https://img.shields.io/badge/Язык-Русский-red)](#русская-версия)

---

## English Version

**WO Mic Smart Connect** is a lightweight but incredibly useful utility that completely automates the process of connecting your smartphone to your PC as a microphone via the popular **WO Mic** app.

No more manual input of constantly changing IP addresses or endless clicking through the interface!

### 🚀 The Problem & Our Solution
If you have a complex home network (multiple routers, Wi-Fi repeaters, frequent switching between 2.4 GHz and 5 GHz bands), your phone constantly changes its IP address and masks its MAC address. Conventional scripts break down, and connecting the microphone manually each time becomes tedious.

`WO Mic Smart Connect` solves this fundamentally:
1. **Smart Port Scanner:** The program lightning-fast (in ~1-2 secs) scans all your PC's subnets for the specific open port `8125` (the default port for the WO Mic server). It completely ignores IP or MAC addresses!
2. **Absolute Automation:** The script doesn't just find the needed IP address. It **independently** launches the *WO Mic Client* on your computer, presses the hidden buttons in the interface, inputs the found IP address, clicks "Connect," and instantly minimizes the program to the system tray.

You just need to **run a single shortcut on your PC** — everything else happens like magic. ✨

### ⚙️ Features
- **100% Reliability:** Works stably regardless of how convoluted your home Wi-Fi network is.
- **No Phantom Clicks:** Interface automation (`pywinauto`) interacts with the client's buttons directly by their internal IDs (rather than blindly simulating keyboard presses). You can move your mouse during the connection process, and the script won't make a mistake.
- **Tray Support:** Instantly hides the window out of sight after a successful connection.
- **Clipboard Safety:** The program does not litter your working clipboard.
- **Standalone `.exe`:** A compiled version is available, requiring no Python installation.

### 🛠 Installation & Usage

#### Option 1 (For quick setup):
1. Launch the WO Mic app on your phone and press **Play** (Start the server).
2. Download `find_phone.exe` from the Releases section.
3. Double-click it to run. You're done! 

*(We recommend creating a shortcut on your Desktop for one-click connections)*

#### Option 2 (For developers):
1. Install the dependency: `pip install pywinauto`
2. Ensure the WO Mic client is installed in its default system path (the shortcut should be at `AppData\Roaming\Microsoft\Windows\Start Menu\Programs\WO Mic Client\WO Mic Client.lnk`), or change the `womic_path` variable in the source code.
3. Run: 
```bash
python find_phone.py
```

### 📌 Dependencies
To run the source code `find_phone.py`, you need:
- Python 3.x
- `pywinauto` *(the script can install this automatically on its first run)*

If you are using the `.exe` version, no dependencies are required.

---

## Русская версия

**WO Mic Smart Connect** — это небольшая, но невероятно полезная утилита, которая полностью автоматизирует процесс подключения телефона к ПК в качестве микрофона через популярное приложение **WO Mic**. 

Больше никакого ручного ввода меняющихся IP-адресов и бесконечных кликов по интерфейсу! 

### 🚀 В чем проблема и как мы её решили?
Если у вас дома сложная сеть (несколько роутеров, Wi-Fi репитеры, переход между 2.4 ГГц и 5 ГГц), ваш телефон постоянно меняет IP-адреса и маскирует MAC-адреса. Обычные скрипты ломаются, а подключать микрофон руками каждый раз — утомительно.

`WO Mic Smart Connect` решает это в корне:
1. **Умный сканер портов:** Программа молниеносно (за ~1-2 сек) сканирует все подсети вашего ПК на наличие специфического открытого порта `8125` (стандартный порт сервера WO Mic). Ей абсолютно неважен ни IP, ни MAC-адрес вашего телефона!
2. **Абсолютная автоматизация:** Скрипт не просто находит нужный IP-адрес. Он **самостоятельно** запускает на вашем компьютере *WO Mic Client*, нажимает скрытые кнопки в интерфейсе, вписывает найденный IP-адрес, нажимает "Connect" и мгновенно сворачивает программу в системный трей.

Вам достаточно просто **запустить один ярлык на ПК** — всё остальное произойдет по волшебству. ✨

### ⚙️ Особенности
- **100% надежность:** Работает стабильно вне зависимости от того, как сильно запутана ваша домашняя Wi-Fi сеть.
- **Никаких фантомных кликов:** Автоматизация интерфейса (`pywinauto`) обращается к кнопкам клиента напрямую по их внутренним ID (а не имитирует нажатия клавиатуры вслепую). Вы можете двигать мышкой во время подключения, и скрипт не ошибется.
- **Поддержка трея:** Мгновенно убирает окно с глаз долой после успешного коннекта.
- **Безопасность буфера обмена:** Программа не "мусорит" в вашем рабочем буфере обмена.
- **Standalone `.exe`:** Доступна скомпилированная версия, для которой не нужен установленный Python.

### 🛠 Установка и использование

#### Вариант 1 (Для быстрых пользователей):
1. Запустите приложение WO Mic на телефоне и нажмите **Play** (Запустить сервер).
2. Скачайте `find_phone.exe` из раздела Releases.
3. Запустите его двойным кликом. Готово! 

*(Рекомендуем вынести созданный ярлык на Рабочий стол для подключения в один клик)*

#### Вариант 2 (Для разработчиков):
1. Установите зависимость: `pip install pywinauto`
2. Убедитесь, что клиент WO Mic установлен по стандартному пути в системе (ярлык должен лежать в `AppData\Roaming\Microsoft\Windows\Start Menu\Programs\WO Mic Client\WO Mic Client.lnk`), либо измените переменную `womic_path` в исходном коде.
3. Запустите: 
```bash
python find_phone.py
```

### 📌 Зависимости
Для запуска исходного кода `find_phone.py` требуются:
- Python 3.x
- `pywinauto` *(скрипт умеет устанавливать её автоматически при первом запуске)*

Если вы используете `.exe` версию, никакие зависимости не нужны.

---
Сделано с ❤️ для тех, кто ценит свое время и терпеть не может лишние клики.
