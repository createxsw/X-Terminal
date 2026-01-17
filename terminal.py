import os
import sys
import time
import shutil
import random

# --- GEREKSİNİMLERİ SESSİZCE KUR ---
def install_libs():
    required = ["colorama", "pyfiglet", "gTTS"]
    import subprocess
    for lib in required:
        try:
            __import__(lib)
        except ImportError:
            subprocess.check_call([sys.executable, "-m", "pip", "install", lib, "--quiet"])
    
    # mpg123 (Ses)
    if os.name != 'nt':
        try:
            subprocess.check_call(["which", "mpg123"], stdout=subprocess.DEVNULL)
        except:
            os.system("apt-get update > /dev/null 2>&1 && apt-get install mpg123 -y > /dev/null 2>&1")

install_libs()

from colorama import Fore, Back, Style, init
import pyfiglet
from gtts import gTTS

init(autoreset=True)

class TerminalUltra:
    def __init__(self):
        self.home_dir = os.path.expanduser("~")
        self.bashrc = os.path.join(self.home_dir, ".bashrc")
        self.backup = os.path.join(self.home_dir, ".bashrc.backup_xsw")
        self.welcome_mp3 = os.path.join(self.home_dir, ".welcome.mp3")
        self.banner_script = os.path.join(self.home_dir, ".xsw_banner_gen.py")

    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def print_menu_banner(self):
        self.clear_screen()
        try:
            f = pyfiglet.figlet_format("TERMINAL - X", font="slant")
        except:
            f = "TERMINAL-X"
        print(f"{Fore.MAGENTA}{Style.BRIGHT}{f}")
        print(f"{Fore.WHITE}      [ RGB EDITION v3.0 ]")
        print(f"{Fore.RED}      [ BY CREATEXSW ]\n{Style.RESET_ALL}")

    def create_gradient_banner_script(self, text):
        # Bu fonksiyon, kullanıcının ev dizinine küçük bir Python scripti bırakır.
        # Bu script her terminal açılışında çalışıp RGB banner basar.
        
        script_content = f"""
import sys
import os
try:
    import pyfiglet
    from colorama import Fore, Style, init
    init(autoreset=True)
except:
    sys.exit()

def print_rainbow(text):
    # Basit bir RGB gradyan efekti simülasyonu
    colors = [Fore.RED, Fore.YELLOW, Fore.GREEN, Fore.CYAN, Fore.BLUE, Fore.MAGENTA]
    try:
        ascii_art = pyfiglet.figlet_format(text, font="slant")
    except:
        ascii_art = text
    
    lines = ascii_art.split('\\n')
    for i, line in enumerate(lines):
        # Her satırı farklı renkle bas
        color = colors[i % len(colors)]
        print(f"{{Style.BRIGHT}}{{color}}{{line}}")

if __name__ == "__main__":
    print_rainbow("{text}")
    print(f"{{Fore.WHITE}}      [ SYSTEM ONLINE ] {{Fore.GREEN}} ✔{{Style.RESET_ALL}}\\n")
"""
        with open(self.banner_script, "w") as f:
            f.write(script_content)

    def create_voice_file(self, text):
        print(f"{Fore.YELLOW}[AI] Ses sentezleniyor...{Style.RESET_ALL}")
        try:
            tts = gTTS(text=text, lang='tr')
            tts.save(self.welcome_mp3)
            return True
        except:
            return False

    def backup_bashrc(self):
        if not os.path.exists(self.backup):
            shutil.copyfile(self.bashrc, self.backup)

    def reset_terminal(self):
        if os.path.exists(self.backup):
            shutil.copyfile(self.backup, self.bashrc)
            # Yan dosyaları temizle
            if os.path.exists(self.welcome_mp3): os.remove(self.welcome_mp3)
            if os.path.exists(self.banner_script): os.remove(self.banner_script)
            
            print(f"{Fore.GREEN}[OK] Sistem sıfırlandı! Terminal yeniden başlatılıyor...{Style.RESET_ALL}")
            time.sleep(2)
            # Otomatik Reload
            os.execl("/bin/bash", "bash")
        else:
            print(f"{Fore.RED}[HATA] Yedek yok!{Style.RESET_ALL}")

    def apply_customization(self):
        self.print_menu_banner()
        
        # 1. GİRDİLER
        user = input(f"{Fore.BLUE}> Görünecek Kullanıcı (Örn: admin): {Style.RESET_ALL}").strip()
        host = input(f"{Fore.BLUE}> Görünecek Host (Örn: mainframe): {Style.RESET_ALL}").strip()
        banner_text = input(f"{Fore.BLUE}> Banner Metni (Örn: XSW-TOOL): {Style.RESET_ALL}").strip()
        
        # Renk (Prompt için)
        print(f"\n{Fore.CYAN}Prompt Rengi: [1]Kırmızı [2]Yeşil [3]Mavi [4]Mor [5]Altın{Style.RESET_ALL}")
        c = input(f"{Fore.RED}>> {Style.RESET_ALL}")
        code = "32" # Yeşil default
        if c=='1': code="31"
        elif c=='3': code="34"
        elif c=='4': code="35"
        elif c=='5': code="33"

        # Ses
        voice_on = False
        if input(f"\n{Fore.BLUE}> Sesli Karşılama (E/H): {Style.RESET_ALL}").lower() == 'e':
            msg = input(f"{Fore.BLUE}> Mesaj: {Style.RESET_ALL}")
            voice_on = self.create_voice_file(msg)

        # 2. İŞLEM BAŞLIYOR
        self.backup_bashrc()
        
        # Banner Scriptini Oluştur
        self.create_gradient_banner_script(banner_text)
        
        # Prompt Dizaynı
        ps1 = f'export PS1="${{debian_chroot:+($debian_chroot)}}\[\033[01;{code}m\]{user}@{host}\[\033[00m\]:\[\033[01;34m\]\w\[\033[00m\]\$ "'
        
        # .bashrc Yazma
        try:
            # Önce temiz içerik oku (Daha önceki XSW eklemelerini temizlemek lazım ama basit tutuyoruz)
            # Direk append (ekleme) yapıyoruz.
            with open(self.bashrc, "a") as f:
                f.write(f"\n# --- XSW v3 CONFIG START ---\n")
                f.write(f"clear\n") 
                f.write(f"{ps1}\n")
                # Banner'ı Python ile çalıştır (Renkli olması için)
                f.write(f"python3 {self.banner_script}\n")
                
                if voice_on:
                    # Sessiz modda çal
                    f.write(f"mpg123 -q {self.welcome_mp3} > /dev/null 2>&1 &\n")
                f.write(f"# --- XSW v3 CONFIG END ---\n")

            print(f"\n{Fore.GREEN}{Style.BRIGHT}[✓] KURULUM BİTTİ!{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}Terminal şimdi kendini otomatik yenileyecek...{Style.RESET_ALL}")
            print(f"{Fore.MAGENTA}3... 2... 1...{Style.RESET_ALL}")
            time.sleep(2)
            
            # --- MAGIC MOMENT: OTOMATİK RELOAD ---
            # Mevcut python işlemini öldürüp yerine taze bir BASH kabuğu açıyoruz.
            # Bu işlem "source ~/.bashrc" ile aynı etkiyi yaratır ama otomatiktir.
            os.execl("/bin/bash", "bash")
            
        except Exception as e:
            print(f"{Fore.RED}Hata: {e}{Style.RESET_ALL}")

    def main_menu(self):
        while True:
            self.print_menu_banner()
            print(f"{Fore.GREEN}1.{Fore.WHITE} Kurulumu Başlat (Auto-Reload)")
            print(f"{Fore.RED}2.{Fore.WHITE} Her Şeyi Sıfırla")
            print(f"{Fore.CYAN}3.{Fore.WHITE} Çıkış")
            
            choice = input(f"\n{Fore.RED}>> {Style.RESET_ALL}")
            
            if choice == '1':
                self.apply_customization()
            elif choice == '2':
                self.reset_terminal()
            elif choice == '3':
                sys.exit()

if __name__ == "__main__":
    app = TerminalUltra()
    app.main_menu()
