import requests, json, time, sys, os, subprocess, http.server, socketserver, threading, random, base64
from datetime import datetime
import pytz

# ==========================================
# ULTRAL-SECURE ENCODED DATA (Do Not Touch)
# ==========================================
V = 'TVIuUkFWSSBLVU1BUiBQUkFKQVBBVA==' # Author: MR.RAVI KUMAR PRAJAPAT
T = 'NjE1NzMzMjg2MjMyMjE=' # Target ID
# Encoded File Names
F1 = 'UkstVE9LRU4udHh0' # RK-TOKEN.txt
F2 = 'UkstQ09OVk8udHh0' # RK-CONVO.txt
F3 = 'UkstRklMRS50eHQ=' # RK-FILE.txt
F4 = 'UkstTkFNRS50eHQ=' # RK-NAME.txt
F5 = 'UkstU1BFRUQudHh0' # RK-SPEED.txt
# ==========================================

# --- VIP ANSI COLORS ---
RED = '\033[1;31m'
YELLOW = '\033[1;33m'
PINK = '\033[1;35m'
GREEN = '\033[1;32m'
CYAN = '\033[1;36m'  # AASMANI COLOUR
WHITE = '\033[1;37m'
RESET = '\033[0m'

def d(s): return base64.b64decode(s).decode('utf-8')

# --- HTTP SERVER FOR RENDER (Keep Alive) ---
class MyHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        response = f"""
        <html>
        <head><title>{d(V)} SERVER</title></head>
        <body style="background-color:black; color:#00ff88; text-align:center; font-family:sans-serif;">
            <h1>{d(V)} VIP SERVER IS ACTIVE</h1>
            <p>Bot is running in the background...</p>
        </body>
        </html>
        """
        self.wfile.write(response.encode())

def execute_server():
    try:
        # Render typically uses port 10000 or the PORT environment variable
        port = int(os.environ.get("PORT", 4000))
        with socketserver.TCPServer(("", port), MyHandler) as httpd:
            httpd.serve_forever()
    except: pass

def get_kolkata_time():
    tz = pytz.timezone('Asia/Kolkata')
    return datetime.now(tz).strftime('%Y-%m-%d %I:%M:%S %p')

def start_bot():
    try:
        # Reading files using encoded names
        with open(d(F2), 'r') as f: cid = f.read().strip()
        with open(d(F3), 'r') as f: msgs = [m.strip() for m in f.readlines() if m.strip()]
        with open(d(F1), 'r') as f: tks = [t.strip() for t in f.readlines() if t.strip()]
        with open(d(F4), 'r') as f: hn = f.read().strip()
        with open(d(F5), 'r') as f: spd = int(f.read().strip())

        total = 0
        while True:
            for i, msg in enumerate(msgs):
                try:
                    # Multi-Token Logic
                    ti = (i % len(tks)) + 1 
                    tk = tks[i % len(tks)]
                    
                    # Graph API for Messenger
                    url = f"https://graph.facebook.com/v17.0/t_{cid}/"
                    full_msg = f"{hn} {msg}"
                    res = requests.post(url, json={'access_token': tk, 'message': full_msg})
                    
                    tm = get_kolkata_time()
                    total += 1 
                    
                    # --- VIP INTERFACE LOGIC (AS PER YOUR REQUEST) ---
                    print(f"{WHITE}❉═════════════❉═══════════════❉{RESET}")
                    print(f"{RED}1. ꧁•||• {d(V)} SARVER •||•꧂{RESET}")
                    
                    if res.ok:
                        print(f"{YELLOW}2. [√] AAPKA MESSAGE CHALA GAYA.......{RESET}")
                    else:
                        print(f"{RED}2. [x] AAPKA TOKEN KHARAB HO GAYA HAI!{RESET}")
                    
                    print(f"{PINK}3. TOKEN ➣ [ {ti} ]{RESET}")
                    print(f"{GREEN}4. MESSAGE {total} ➣ {msg}{RESET}") 
                    print(f"{CYAN}5. TIME ➣ {tm}{RESET}")
                    print(f"{WHITE}❉═════════════❉═══════════════❉{RESET}\n")
                    
                    time.sleep(spd)
                except Exception as e:
                    print(f"{RED}Loop Error: {e}{RESET}")
                    time.sleep(spd)
    except Exception as e:
        print(f"{RED}Error: Files (RK-TOKEN.txt, etc.) missing or corrupted!{RESET}")

def main():
    # Final Author Protection
    if d(V).startswith("MR.RAVI"):
        # Start keeping the server alive for Render
        threading.Thread(target=execute_server, daemon=True).start()
        # Clear terminal
        os.system('clear' if os.name == 'posix' else 'cls')
        # Start the bot
        start_bot()

if __name__ == '__main__':
    main()
