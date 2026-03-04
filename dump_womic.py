import subprocess, socket, concurrent.futures

def check_port(ip):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.3)
        if s.connect_ex((ip, 8125)) == 0:
            return ip
    except: pass
    finally: s.close()
    return None

ips = []
res = subprocess.run(['arp', '-a'], capture_output=True, text=True, encoding='cp866')
for line in res.stdout.split('\n'):
    parts = line.split()
    if len(parts) >= 1 and parts[0].count('.') == 3:
        ips.append(parts[0])

print(f"Scanning {len(ips)} IPs for WO Mic port 8125...")
found = []
with concurrent.futures.ThreadPoolExecutor(max_workers=50) as ex:
    for ip in ex.map(check_port, ips):
        if ip: found.append(ip)

print("Found phones at:", found)
