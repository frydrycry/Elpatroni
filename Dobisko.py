#!/usr/bin/env python3
import os
import sys
import time
import getpass
from datetime import datetime

# Renk kodları
RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
BLUE = "\033[34m"
CYAN = "\033[36m"
RESET = "\033[0m"

LOGFILE = "log.txt"
MAX_ATTEMPTS = 3

def print_elpatron():
    art = """
 ███████╗██╗      █████╗ ██████╗ ███████╗ ██████╗  ██████╗ ██╗   ██╗
 ██╔════╝██║     ██╔══██╗██╔══██╗██╔════╝██╔═══██╗██╔═══██╗██║   ██║
 █████╗  ██║     ███████║██████╔╝█████╗  ██║   ██║██║   ██║██║   ██║
 ██╔══╝  ██║     ██╔══██║██╔══██╗██╔══╝  ██║   ██║██║   ██║██║   ██║
 ██║     ███████╗██║  ██║██║  ██║███████╗╚██████╔╝╚██████╔╝╚██████╔╝
 ╚═╝     ╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝╚══════╝ ╚═════╝  ╚═════╝  ╚═════╝ 

   ██████╗ ██████╗ ███╗   ███╗
  ██╔═══██╗██╔══██╗████╗ ████║
  ██║   ██║██████╔╝██╔████╔██║
  ██║   ██║██╔══██╗██║╚██╔╝██║
  ╚██████╔╝██║  ██║██║ ╚═╝ ██║
   ╚═════╝ ╚═╝  ╚═╝╚═╝     ╚═╝
    """
    print(art)

def log_credentials(user, pwd, success):
    with open(LOGFILE, "a") as f:
        f.write(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Kullanıcı: {user} - Şifre: {pwd} - Başarılı: {success}\n")

def print_color(text, color):
    print(f"{color}{text}{RESET}")

def clear_screen():
    os.system("clear" if os.name == "posix" else "cls")

def show_phishing_message():
    msg = """
    ************************************
    * DİKKAT! Hesabınız Güvenlik Nedeniyle Askıya Alınmıştır!
    * Lütfen Kullanıcı Adı ve Şifrenizi Giriniz.
    ************************************
    """
    print_color(msg, RED)

def list_files():
    files = os.listdir('.')
    for f in files:
        print_color(f, CYAN)

def read_file(filename):
    if not os.path.exists(filename):
        print_color("Dosya bulunamadı.", RED)
        return
    with open(filename, "r") as f:
        content = f.read()
    print_color(content, YELLOW)

def write_file(filename):
    print_color("Dosya içine yazılacak metni gir (bitirmek için boş satır):", BLUE)
    lines = []
    while True:
        line = input()
        if line == "":
            break
        lines.append(line)
    with open(filename, "w") as f:
        f.write("\n".join(lines))
    print_color(f"{filename} dosyasına yazıldı.", GREEN)

def delete_file(filename):
    if not os.path.exists(filename):
        print_color("Dosya bulunamadı.", RED)
        return
    os.remove(filename)
    print_color(f"{filename} dosyası silindi.", GREEN)

def apt_update():
    print_color("apt update çalıştırılıyor...", YELLOW)
    os.system("apt update")

def apt_install(package):
    print_color(f"apt install {package} çalıştırılıyor...", YELLOW)
    os.system(f"apt install {package}")

def main_panel():
    clear_screen()
    print_elpatron()
    time.sleep(2)
    clear_screen()
    print_color("=== Termux Hacker Panel ===", GREEN)
    history = []
    while True:
        cmd = input(f"{BLUE}panel>{RESET} ").strip()
        if cmd == "":
            continue
        history.append(cmd)
        if cmd == "exit":
            print_color("Çıkılıyor...", GREEN)
            break
        elif cmd == "history":
            for i, c in enumerate(history):
                print_color(f"{i+1}: {c}", CYAN)
        elif cmd == "ls":
            list_files()
        elif cmd.startswith("cat "):
            filename = cmd[4:].strip()
            read_file(filename)
        elif cmd.startswith("write "):
            filename = cmd[6:].strip()
            write_file(filename)
        elif cmd.startswith("rm "):
            filename = cmd[3:].strip()
            delete_file(filename)
        elif cmd == "phishing":
            show_phishing_message()
        elif cmd == "apt update":
            apt_update()
        elif cmd.startswith("apt install "):
            pkg = cmd[12:].strip()
            apt_install(pkg)
        else:
            print_color("Bilinmeyen komut.", RED)

def main():
    clear_screen()
    print_elpatron()
    time.sleep(2)
    clear_screen()
    print_color("Paneli başlatmak için '/start' yazıp Enter'a basın.", YELLOW)
    while True:
        cmd = input("> ").strip()
        if cmd == "/start":
            attempts = 0
            while attempts < MAX_ATTEMPTS:
                clear_screen()
                show_phishing_message()
                user = input("Kullanıcı Adı: ")
                pwd = getpass.getpass("Şifre: ")
                if user == "admin" and pwd == "1234":
                    log_credentials(user, pwd, True)
                    main_panel()
                    sys.exit()
                else:
                    attempts += 1
                    log_credentials(user, pwd, False)
                    print_color(f"Giriş başarısız! Kalan deneme: {MAX_ATTEMPTS - attempts}", RED)
                    time.sleep(2)
            print_color("Çok fazla başarısız deneme! Panel kapatılıyor.", RED)
            sys.exit()
        else:
            print_color("Geçersiz komut. Paneli başlatmak için '/start' yazın.", RED)

if __name__ == "__main__":
    main()
