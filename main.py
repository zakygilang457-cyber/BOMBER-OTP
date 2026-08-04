#!/usr/bin/env python3
# main.py - OTP Spammer Utama
# Author: GILZZ

import sys
import os
import time
import re
import threading
import signal
from colorama import Fore, Style, init

from main_engine import run_single_round, run_infinite_loop, run_turbo_mode

init(autoreset=True)

VERSION = "3.0.0"
AUTHOR = "GILZZ"
TOTAL_API = 0

# Data eksekusi
exec_data = {
    'target': '',
    'threads': 10,
    'total_api': 67,
    'status': 'Initializing...',
    'progress': 0,
    'sent': 0,
    'success': 0,
    'failed': 0,
    'last_log': 'Starting...',
    'start_time': None
}

selected = 0
menu_items = [
    {"name": "Single Round", "desc": "Kirim sekali ke semua API", "mode": "single"},
    {"name": "Infinite Loop", "desc": "Kirim berulang dengan jeda", "mode": "infinite"},
    {"name": "Turbo Mode", "desc": "Multi-thread super cepat", "mode": "turbo"},
    {"name": "Target List", "desc": "Lihat daftar target API", "mode": "list"},
    {"name": "Keluar", "desc": "Tutup aplikasi", "mode": "exit"}
]

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def get_key():
    try:
        import tty, termios
        fd = sys.stdin.fileno()
        old_settings = termios.tcgetattr(fd)
        try:
            tty.setraw(sys.stdin.fileno())
            ch = sys.stdin.read(1)
            if ch == '\x1b':
                ch += sys.stdin.read(2)
            return ch
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
    except:
        try:
            import msvcrt
            return msvcrt.getch().decode()
        except:
            return None

def get_total_api():
    try:
        from targets import TARGETS
        return len(TARGETS)
    except:
        return 0

def banner():
    total = get_total_api()
    print(f"""
{Fore.CYAN}╔══════════════════════════════════════════════════════════════╗
║                                                                          ║
║  {Fore.GREEN} ██████╗ ██╗██╗     ███████╗███████╗{Fore.CYAN}              ║
║  {Fore.GREEN}██╔════╝ ██║██║     ╚══███╔╝╚══███╔╝{Fore.CYAN}              ║
║  {Fore.GREEN}██║  ███╗██║██║       ███╔╝   ███╔╝ {Fore.CYAN}              ║
║  {Fore.GREEN}██║   ██║██║██║      ███╔╝   ███╔╝  {Fore.CYAN}              ║
║  {Fore.GREEN}╚██████╔╝██║███████╗███████╗███████╗{Fore.CYAN}              ║
║  {Fore.GREEN} ╚═════╝ ╚═╝╚══════╝╚══════╝╚══════╝{Fore.CYAN}              ║
║                                                                          ║
║  {Fore.YELLOW}╔══════════════════════════════════════════════════════════════╗{Fore.CYAN}║
║  {Fore.YELLOW}║  {Fore.WHITE}🔥 OTP SPAMMER PREMIUM {Fore.YELLOW}│ {Fore.GREEN}APIs: {total} {Fore.YELLOW}│ {Fore.CYAN}Ver: {VERSION}  {Fore.YELLOW}║{Fore.CYAN}║
║  {Fore.YELLOW}║  {Fore.WHITE}👤 Author: {AUTHOR} {Fore.YELLOW}│ {Fore.WHITE}📱 TikTok: @gilzz_    {Fore.YELLOW}║{Fore.CYAN}║
║  {Fore.YELLOW}╚══════════════════════════════════════════════════════════════╝{Fore.CYAN}║
╚══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}
""")

def menu():
    global selected
    print(f"""
{Fore.CYAN}┌──────────────────────────────────────────────────────────────┐
│  {Fore.WHITE}📋 MENU UTAMA {Fore.CYAN}│ {Fore.GREEN}{AUTHOR} - OTP Spammer{Fore.CYAN}                         │
├──────────────────────────────────────────────────────────────┤{Style.RESET_ALL}
""")
    for i, item in enumerate(menu_items):
        if i == selected:
            print(f"{Fore.CYAN}│  {Fore.GREEN}▶ {Fore.YELLOW}{item['name']:<16}{Fore.CYAN}─ {Fore.WHITE}{item['desc']:<36}{Fore.CYAN}│{Style.RESET_ALL}")
        else:
            print(f"{Fore.CYAN}│     {Fore.WHITE}{item['name']:<16}{Fore.CYAN}─ {Fore.WHITE}{item['desc']:<36}{Fore.CYAN}│{Style.RESET_ALL}")
    print(f"""
{Fore.CYAN}├──────────────────────────────────────────────────────────────┤
│  {Fore.YELLOW}↑/↓{Fore.CYAN} Navigasi  {Fore.YELLOW}ENTER{Fore.CYAN} Pilih  {Fore.YELLOW}Q{Fore.CYAN} Keluar  {Fore.YELLOW}CTRL+C{Fore.CYAN} Stop  │
└──────────────────────────────────────────────────────────────┘{Style.RESET_ALL}
""")

def show_targets():
    clear()
    print(f"{Fore.CYAN}╔══════════════════════════════════════════════════════════════╗")
    print(f"║  {Fore.WHITE}📱 DAFTAR TARGET API {Fore.CYAN}│ {Fore.GREEN}{AUTHOR} - OTP Spammer{Fore.CYAN}    ║")
    print(f"╚══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}")
    try:
        from targets import TARGETS
        for i, t in enumerate(TARGETS, 1):
            name = t.get('name', 'Unknown')
            post_type = t.get('post_type', 'unknown')
            status = f"{Fore.GREEN}✓{Style.RESET_ALL}" if t.get('success_on') else f"{Fore.YELLOW}?{Style.RESET_ALL}"
            print(f"  {Fore.CYAN}{i:>3}.{Style.RESET_ALL} {Fore.WHITE}{name:<25}{Style.RESET_ALL} {Fore.GREEN}{post_type:<12}{Style.RESET_ALL} {status}")
        print(f"\n{Fore.YELLOW}Total: {len(TARGETS)} API{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}✗ Error: {e}{Style.RESET_ALL}")
    print(f"\n{Fore.CYAN}Tekan ENTER untuk kembali...{Style.RESET_ALL}")
    input()

def show_progress(data):
    clear()
    print(f"{Fore.CYAN}╔{'═'*58}╗")
    print(f"║  {Fore.WHITE}⚡ {AUTHOR} - OTP SPAMMER{Fore.CYAN}{' ' * (33 - len(AUTHOR))}║")
    print(f"╠{'═'*58}╣")
    print(f"║  Target   : {Fore.YELLOW}{data.get('target', 'N/A'):<42}{Fore.CYAN}║")
    print(f"║  Threads  : {Fore.YELLOW}{data.get('threads', 5):<42}{Fore.CYAN}║")
    print(f"║  APIs     : {Fore.YELLOW}{data.get('total_api', 0):<42}{Fore.CYAN}║")
    print(f"║  Status   : {Fore.GREEN}{data.get('status', 'Running...'):<42}{Fore.CYAN}║")
    
    prog = data.get('progress', 0)
    bar = '█' * int(40 * prog / 100) + '░' * (40 - int(40 * prog / 100))
    print(f"║  Progress : {Fore.CYAN}[{Fore.GREEN}{bar}{Fore.CYAN}] {prog}%{Fore.CYAN}{' ' * (58 - 14 - len(f'[{bar}] {prog}%'))}║")
    print(f"╠{'═'*58}╣")
    
    sent = data.get('sent', 0)
    success = data.get('success', 0)
    failed = data.get('failed', 0)
    rate = (success / (sent + 1)) * 100 if sent > 0 else 0
    print(f"║  Sent: {Fore.YELLOW}{sent:>4}{Fore.CYAN}  Success: {Fore.GREEN}{success:>4}{Fore.CYAN}  Failed: {Fore.RED}{failed:>4}{Fore.CYAN}  Rate: {Fore.YELLOW}{rate:>5.1f}%{Fore.CYAN}  ║")
    
    if data.get('start_time'):
        elapsed = int(time.time() - data['start_time'])
        print(f"║  Elapsed: {Fore.WHITE}{elapsed//60:02d}:{elapsed%60:02d}{Fore.CYAN}{' ' * (58 - 12 - len(f'{elapsed//60:02d}:{elapsed%60:02d}'))}║")
    
    log = data.get('last_log', '')[:40]
    if log:
        color = Fore.GREEN if 'success' in log.lower() else Fore.RED if any(x in log.lower() for x in ['fail','error','timeout']) else Fore.WHITE
        print(f"║  Log    : {color}{log:<40}{Fore.CYAN}║")
    
    print(f"║  {Fore.GREEN}👤 {AUTHOR} - OTP Spammer{Fore.CYAN}{' ' * (58 - 12 - len(AUTHOR))}║")
    print(f"╚{'═'*58}╝{Style.RESET_ALL}")

def get_target():
    clear()
    print(f"""
{Fore.CYAN}╔══════════════════════════════════════════════════════════════╗
║  {Fore.WHITE}📱 MASUKKAN NOMOR TARGET{Fore.CYAN}                                  ║
║  {Fore.YELLOW}Contoh: 08123456789 atau 628123456789{Fore.CYAN}                   ║
╚══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}
""")
    return input(f"\n{Fore.GREEN}➜ {Style.RESET_ALL}").strip()

def run_spam(mode):
    global exec_data
    
    target = get_target()
    if not target:
        print(f"\n{Fore.RED}✗ Nomor tidak boleh kosong!{Style.RESET_ALL}")
        time.sleep(1)
        return
    
    target = re.sub(r'[^0-9]', '', target)
    if target.startswith('0'):
        target = '62' + target[1:]
    
    if mode == "single":
        engine = run_single_round
        threads = 5
        mode_name = "Single Round"
    elif mode == "infinite":
        engine = run_infinite_loop
        threads = 5
        mode_name = "Infinite Loop"
    elif mode == "turbo":
        engine = run_turbo_mode
        threads = 16
        mode_name = "Turbo Mode"
    else:
        return
    
    total_api = get_total_api()
    
    print(f"\n{Fore.YELLOW}⚠️  Menjalankan {mode_name}...{Style.RESET_ALL}")
    print(f"{Fore.CYAN}   Tekan {Fore.RED}CTRL+C{Fore.CYAN} untuk berhenti{Style.RESET_ALL}\n")
    time.sleep(1)
    
    exec_data.update({
        'target': target,
        'threads': threads,
        'total_api': total_api,
        'status': 'Running...',
        'progress': 0,
        'sent': 0,
        'success': 0,
        'failed': 0,
        'start_time': time.time()
    })
    
    stop_display = False
    
    def display_updater():
        while not stop_display:
            show_progress(exec_data)
            time.sleep(0.2)
    
    display_thread = threading.Thread(target=display_updater, daemon=True)
    display_thread.start()
    
    def callback(name, status, detail=""):
        exec_data['last_log'] = f"{name}: {status}"
        if status == "SUCCESS":
            exec_data['success'] += 1
        elif status in ["FAIL", "ERROR", "TIMEOUT", "RATE_LIMIT", "BLOCKED"]:
            exec_data['failed'] += 1
        exec_data['sent'] += 1
        total = exec_data.get('total_api', 1)
        exec_data['progress'] = min(100, int((exec_data['sent'] / total) * 100))
    
    try:
        result = engine(target=target, callback=callback)
        exec_data['status'] = 'Completed' if result else 'Failed'
    except KeyboardInterrupt:
        exec_data['status'] = 'Stopped'
        print(f"\n\n{Fore.YELLOW}⚠️ Proses dihentikan user{Style.RESET_ALL}")
    finally:
        stop_display = True
        time.sleep(0.5)
    
    show_progress(exec_data)
    print(f"\n{Fore.GREEN}✓ Proses selesai!{Style.RESET_ALL}")
    print(f"\n{Fore.YELLOW}⏎ Tekan Enter untuk kembali...{Style.RESET_ALL}")
    input()

def main():
    global selected
    
    while True:
        try:
            clear()
            banner()
            menu()
            
            if os.path.exists("/data/data/com.termux/files/usr"):
                key = get_key()
                if key == '\x1b[A':
                    selected = (selected - 1) % len(menu_items)
                elif key == '\x1b[B':
                    selected = (selected + 1) % len(menu_items)
                elif key in ['\r', '\n']:
                    choice = menu_items[selected]
                    if choice['mode'] == 'exit':
                        print(f"\n{Fore.GREEN}✓ Sampai jumpa!{Style.RESET_ALL}")
                        sys.exit(0)
                    elif choice['mode'] == 'list':
                        show_targets()
                    else:
                        run_spam(choice['mode'])
                elif key in ['q', 'Q']:
                    print(f"\n{Fore.GREEN}✓ Sampai jumpa!{Style.RESET_ALL}")
                    sys.exit(0)
            else:
                print(f"\n{Fore.YELLOW}ℹ️  Mode keyboard tidak tersedia{Style.RESET_ALL}")
                print(f"{Fore.CYAN}   [1] Single Round{Style.RESET_ALL}")
                print(f"{Fore.CYAN}   [2] Infinite Loop{Style.RESET_ALL}")
                print(f"{Fore.CYAN}   [3] Turbo Mode{Style.RESET_ALL}")
                print(f"{Fore.CYAN}   [4] Target List{Style.RESET_ALL}")
                print(f"{Fore.CYAN}   [5] Keluar{Style.RESET_ALL}")
                choice = input(f"\n{Fore.WHITE}Pilih (1-5): {Style.RESET_ALL}").strip()
                if choice == "5":
                    print(f"\n{Fore.GREEN}✓ Sampai jumpa!{Style.RESET_ALL}")
                    sys.exit(0)
                elif choice == "4":
                    show_targets()
                elif choice in ["1", "2", "3"]:
                    mode_map = {"1": "single", "2": "infinite", "3": "turbo"}
                    run_spam(mode_map[choice])
                else:
                    print(f"{Fore.RED}✗ Pilihan tidak valid!{Style.RESET_ALL}")
                    time.sleep(1)
        except KeyboardInterrupt:
            print(f"\n\n{Fore.GREEN}✓ Sampai jumpa!{Style.RESET_ALL}")
            sys.exit(0)
        except Exception as e:
            print(f"\n{Fore.RED}✗ Error: {e}{Style.RESET_ALL}")
            time.sleep(1)

if __name__ == "__main__":
    main()