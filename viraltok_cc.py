import requests as req
import json as js
import os as o
import time as t

from colorama import *

init(autoreset=True)

class ViralTok:
    def Views(vid_id):

        amount = input(Fore.LIGHTYELLOW_EX + "[?] amount of times to run ts bot >> " + Fore.RESET)
        
        endpoint = 'https://viraltok.cc/api/send_views.php'

        headers = {
            'accept': '*/*',
            'accept-encoding': 'gzip, deflate, br, zstd',
            'accept-language': 'en-US,en;q=0.9',
            'connection': 'keep-alive',
            'content-length': '34',
            'content-type': 'application/json',
            'cookie': 'PHPSESSID=jlsdu52sd81a8ktv99vri6cbk8',
            'host': 'viraltok.cc',
            'origin': 'https://viraltok.cc',
            'referer': 'https://viraltok.cc/',
            'sec-ch-ua': '"Not(A:Brand";v="8", "Chromium";v="144", "Google Chrome";v="144"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Windows"',
            'sec-fetch-dest': 'empty',
            'sec-fetch-mode': 'cors',
            'sec-fetch-site': 'same-origin',
            'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36'
        }

        payload = {
            "video_id": vid_id
        }

        for i in range(int(amount)):
            r = req.post(endpoint, headers=headers, json=payload, verify=False)
            Data = js.loads(r.text)

            if Data.get('success') == True:
                print(Fore.GREEN + f"[+] 100 views sent to {vid_id}" + Fore.RESET)
                print(Fore.GREEN + f"[+] waiting 150 secs b4 next request" + Fore.RESET)
                t.sleep(150)
            else:
                print(Fore.RED + "[-] failed bc ur a jew ig" + Fore.RESET)
                print(Fore.RED + "[-] waiting 150 secs b4 next request" + Fore.RESET)
                t.sleep(150)

if __name__ == "__main__":
    o.system("cls")
    o.system("title tt site view bot by unjversql/Lucas")

    __bnr = r"""
             _                          _ 
            (_)                        | |
 _   _ _ __  ___   _____ _ __ ___  __ _| |
| | | | '_ \| \ \ / / _ \ '__/ __|/ _` | |
| |_| | | | | |\ V /  __/ |  \__ \ (_| | |
 \__,_|_| |_| | \_/ \___|_|  |___/\__, |_|
           _/ |                      | |  
          |__/                       |_|  
made by unjversql | Lucas"""
    
    print(Fore.LIGHTBLACK_EX + __bnr + Fore.RESET)
    
    vid_id = input(Fore.LIGHTYELLOW_EX + "[?] tt vid id >> " + Fore.RESET)
    ViralTok.Views(vid_id)