
import os
#os.system('pip install ms4')
#os.system('pip install dictionary')
import requests
from rich.console import Console
from rich.table import Table
from rich.text import Text
from ms4 import InfoTik  # Ensure InfoTik is correctly implemented in ms4

A0="\033[1;30m"
A1="\033[1;31m"
A2="\033[1;32m"
A3="\033[1;33m"
A4="\033[1;34m"
A5="\033[1;35m"
A6="\033[1;36m"
A7="\033[1;37m"
dot2=f' {A1}[{A2}◉{A1}]{A2}'
dot1=f'{A1}[{A2}◉{A1}]{A2}'
Tik=f'{A1}[{A2}√{A1}]{A2}'

logo = (f''' 
{A7}               ┏┓┓┏┓  ┏┓┏┓┏┳┳┳┓  ┏┓┓┏┳┓┏┓┳┓
    {A7}           ┗┓┃┫ ━━┗┓┃┃ ┃┃┣┫━━┃ ┗┫┣┫┣ ┣┫
       {A7}        ┗┛┛┗┛  ┗┛┗┛┗┛┻┻┛  ┗┛┗┛┻┛┗┛┛┗
{A2}┌━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┑
┃   {A3}┏┓┳┳┓┳┓  ┓┏┓┳┳┓┏┓    ┃{A2}Owner    : SK SOJIB          ┃
┃   {A6}┗┓┃┃┃┃┃━━┃┫ ┃┃┃┃┓    ┃FACEBOOK : Sk Sojib          ┃
┃  {A7} ┗┛┛ ┗┛┗  ┛┗┛┻┛┗┗┛    ┃TOOL     : \33[0;44mTIKTOK REPORT \033[0;92m     ┃
┃                   {A6}     ┃{A3}GITHUB   : SK-SOJIB-CYBER    ┃
┃\33[0;101m<═══ SMN-ATTACK-ZONE═══>\033[0;92m┃{A7}VERSION  :  {A0}S-{A2}0.{A6}0            ┃
└▭▬▭▭▬▭▬▭▬▭▬▭▬▬▭▬▭▬▭▬▬▭▬▬┻▭▬▭▭▬▭▬▭▬▭▬▬▭▬▭▬▭▬▭▭▬▭▬▭▬▭▬▭▬┘''')
print(logo)
# Initialize variables
gg = 0
bb = 0
console = Console()

# Join Telegram group (Ensure this URL is correct)
os.system('termux-open-url "https://t.me/SmnAttackZone"')

# Input target username
os.system('clear')
print(logo)
user = input(f"\n\n\n[++]{A2} TARGET USER NAME  : ")
info = InfoTik.TikTok_Info(user)

# Retrieve user info with error handling
try:
    nm = info.get('name', "")
    folo = str(info.get('followers', ""))
    following = str(info.get('following', ""))
    country = f"{info.get('country', '')} {info.get('flag', '')}"
    bio = info.get('bio', "")
    user_id = str(info.get('id', ""))
    private = str(info.get('private', ""))
    date = str(info.get('Date', ""))
    likes = str(info.get('like', ""))
except KeyError as e:
    console.print(f"Missing expected field: {e}", style="bold red")

def killman():
    # Example implementation; adjust as needed
    return {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }

def base_params():
    # Example implementation; adjust as needed
    return {
        "param1": "value1",
        "param2": "value2"
    }

def Report():
    global gg, bb
    url = "https://api16-normal-c-alisg.ttapis.com/aweme/v2/aweme/feedback/"
    headers = killman()
    params = base_params()
    try:
        res = requests.get(url, params=params, headers=headers)
        if '"status_code":0,"status_message":""' in res.text:
            os.system('clear')
            gg += 1
        else:
            os.system('clear')
            bb += 1
    except requests.RequestException as e:
        console.print(f"Request error: {e}", style="bold red")

def display_report():
    total = gg + bb
    
    table.add_column("TYPE", justify="center", style="cyan", no_wrap=True)
    table.add_column("INFO", justify="center", style="magenta")
    
    table.add_row(f"{A2}[01] ACTIVE REPORT COUNT", Text(str(gg), style="green"))
    table.add_row(f"{A1}[02] DEACTIVE REPORT COUNT", Text(str(bb), style="red"))
    table.add_row(f"{A6}[03] TOTAL REPORT", Text(str(total), style="yellow"))
    table.add_row(f"{A4}[04] TEAM = SMN-ATTACK-ZONE", "https://t.me/SmnAttackZone")
    table.add_row(f"{A5}[05] USER NAME", Text(user, style="cyan"))
    table.add_row(f"{A6}[06] NICKNAME ", Text(nm, style="cyan"))
    table.add_row(f"{A7}[07] FOLLOWERS ", Text(folo, style="green"))
    table.add_row(f"{A3}[08] FOLLOWING", Text(following, style="yellow"))
    table.add_row(f"{A5}[10] BIO", Text(bio, style="magenta"))
    table.add_row(f"{A6}[11]ID", Text(user_id, style="cyan"))
    table.add_row(f"{A3}CREATE DATE", Text(date, style="magenta"))
    table.add_row(f"{A2}LIKES", Text(likes, style="green"))
    console.print(table)

# Main loop
while True:
    try:
        Report()
        display_report()
    except Exception as e:
        console.print(f"Error reporting: {e}", style="bold red")
