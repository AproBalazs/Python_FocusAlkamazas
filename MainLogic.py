from xmlrpc import server
import psutil
import time
import customtkinter
from CTkMessagebox import CTkMessagebox
import smtplib, ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import random
import os
import subprocess
from datetime import datetime

class CodeSender:
    def __init__(self):
        self.port = 465  
        self.password = "dhml xszn udcy rllo"
        self.sender_email = "focusapp6@gmail.com"
        self.receiving_email = "migrovee09@gmail.com"
        self.context = ssl.create_default_context()
        self.unlock_code = ""
        self.message = ""

    def generate_unlock_code(self):
        lower = "abcdefghijklmnopqrstuvwxyz"
        upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        numbers = "0123456789"
        symbols = "!@#$%^&*()-."
        string = lower + upper + numbers + symbols
        length = 32
        self.unlock_code = "".join(random.sample(string, length))

    def create_message(self):
        message = MIMEMultipart("alternative")
        message["Subject"] = "Kód az alkalmazás feloldásához"
        message["From"] = self.sender_email
        message["To"] = self.receiving_email
        
        text = f"""\
        Na haló,
        Látom végeztél a tanulással.
        Itt a kód az alkalmazás feloldásához: {self.unlock_code}
        """

        html = f"""\
        <html>
          <body>
            <p><br>
               Na haló!<br>
                 Látom végeztél a tanulással.<br>
                 Itt a kód a fókusz mód feloldásához: <b>{self.unlock_code}</b>
            </p>
          </body>
        </html>
        """
        part1 = MIMEText(text, "plain")
        part2 = MIMEText(html, "html")
        
        message.attach(part1)
        message.attach(part2)
        self.message = message

    def set_receiver(self, receiver):
        self.receiving_email = receiver

    def send_code(self):
        with smtplib.SMTP_SSL("smtp.gmail.com", self.port, context=self.context) as server:
            server.login(self.sender_email, self.password)
            server.sendmail(self.sender_email, self.receiving_email, self.message.as_string())

class AppBlocker:

    def __init__(self):
        self.blocked_apps = []
        self.processes_to_terminate = []
        self.codesender = CodeSender()

    def popup_window(self):
        violation_window = CTkMessagebox(title="Hallod!", message="Húzzál vissza tanulni vagy legyél szánalmas és kérd el a jelszót!", icon="warning")
        violation_window.get()

    def terminate_all_processes_in_one(self, processes):
        for tproc in processes:
            tproc.terminate()
        processes.clear()

    def add_blocked_app(self, app_name):
        self.blocked_apps.append(app_name.lower())
        print("Blokkolt alkalmazások listája:", self.blocked_apps)

    def appblock_logic(self):
        print("Figyelés elindult...")
        self.codesender.generate_unlock_code()
        self.codesender.create_message()
        self.codesender.send_code()

        while True:
            for proc in psutil.process_iter(['name']):
                try:
                    if proc.info['name'].lower() in self.blocked_apps:
                        self.processes_to_terminate.append(proc)
                        #print(f"Bezárva: {proc.info['name']}")
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    continue
            if self.processes_to_terminate.__len__() > 0:
                self.popup_window()
                self.terminate_all_processes_in_one(self.processes_to_terminate)
            time.sleep(2)
            
class WebsiteBlocker:
    def __init__(self):
        self.blocked_sites = []
        self.hosts_path = r"C:\Windows\System32\drivers\etc\hosts"
        self.redirect = "127.0.0.1"

    def add_blocked_site(self, site_url):
        self.blocked_sites.append(site_url)
    
    def flush_dns(self):
        subprocess.run("ipconfig /flushdns", shell=True, capture_output=True)

    def kill_browsers(self):
        browsers = ["chrome.exe", "msedge.exe", "firefox.exe", "opera.exe", "brave.exe"]
        for browser in browsers:
            os.system(f"taskkill /f /im {browser} >nul 2>&1")

    def block_websites(self):
        print(f"[{datetime.now().strftime('%H:%M:%S')}] Munkaidő: Tiltás aktiválása...")
        try:
            with open(self.hosts_path, 'r+') as file:
                content = file.read()
                added_new = False
                for website in self.blocked_sites:
                    if website not in content:
                        file.write(f"\n{self.redirect} {website}")
                        added_new = True

            if added_new:
                    print("Új oldalak hozzáadva. DNS ürítése és böngészők leállítása...")
                    self.flush_dns()
                    self.kill_browsers()
        except PermissionError:
            print("HIBA: Nincs rendszergazdai jog!")

    def unblock_websites(self):
        print(f"[{datetime.now().strftime('%H:%M:%S')}] Szabadidő: Oldalak feloldása...")
        try:
            with open(self.hosts_path, 'r') as file:
                lines = file.readlines()

            with open(self.hosts_path, 'w') as file:
                for line in lines:
                    if not any(website in line for website in self.blocked_sites):
                        file.write(line)
            self.flush_dns()
        except PermissionError:
            print("HIBA: Nincs rendszergazdai jog!")
    
if __name__ == "__main__":
    app_blocker = AppBlocker()
    website_blocker = WebsiteBlocker()
    website_blocker.add_blocked_site("www.facebook.com") 
    website_blocker.add_blocked_site("www.youtube.com")
    app_blocker.add_blocked_app("notepad.exe") 
    app_blocker.add_blocked_app("spotify.exe") 
    current_time = datetime.now()
    while True:
        #website_blocker.block_websites()
        website_blocker.unblock_websites()
        app_blocker.appblock_logic()