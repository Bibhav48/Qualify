from collections import Counter
from termcolor import cprint
from copy import copy
import json, os
import subprocess
import sys
import dotenv
from datetime import datetime
import random



dotenv.load_dotenv()
date = os.getenv('date')
date = datetime.strptime(date,'%m/%d/%Y %I:%M %p')
dotenv.set_key(".env","date",datetime.now().strftime('%m/%d/%Y %I:%M %p'))

url_pt = input("Enter URL for Cricbuzz Table here: ")
if not url_pt:
    url_pt = "https://www.cricbuzz.com/cricket-series/6732/icc-cricket-world-cup-2023/points-table"
url_m = input("Enter URL for ESPN fixtures here: ")
if not url_m:
    url_m = "https://www.espncricinfo.com/series/icc-cricket-world-cup-2023-24-1367856/match-schedule-fixtures-and-results"


diff = datetime.now() - date
flag = True

if diff.seconds/3600 >=1 or flag:
    subprocess.run([sys.executable, "points_table.py"])
    subprocess.run([sys.executable, "matches.py"])
os.system("cls" if os.name == "nt" else "clear")

def load_points_table(path):
    try:
        with open(path) as f:
            datas = json.load(f)
        if not isinstance(datas, list) or len(datas) < 2:
            return None, None
        if not isinstance(datas[0], dict) or not isinstance(datas[1], dict):
            return None, None
        return datas[0], datas[1]
    except (FileNotFoundError, json.JSONDecodeError):
        return None, None


def load_matches(path):
    try:
        with open(path) as f:
            datas = json.load(f)
        if not isinstance(datas, list) or not datas:
            return None
        matches_data = datas[0].get("matches_datas")
        if not isinstance(matches_data, list) or not matches_data:
            return None
        return matches_data
    except (FileNotFoundError, json.JSONDecodeError, AttributeError):
        return None


pt_og, nrr = load_points_table("points_table.json")
matches = load_matches("matches.json")

if not pt_og or not nrr or not matches:
    cprint("Could not fetch or parse live data. Try again later or provide working source URLs.", "red")
    raise SystemExit(0)

TEAMS = sorted(pt_og.keys(),key=lambda x:(-pt_og[x],-nrr[x]))
all_possibilities=[]

indexes = [index[2:].zfill(len(matches)) for index in map(bin,range(2**(len(matches))))]
for CASE in TEAMS:
    test_count = 0
    for count,index in enumerate(indexes,start=1):
        pt = copy(pt_og)
        possibility = [match_detail[int(index)] for match_detail,index in zip(matches,list(index))] 
        for team in TEAMS:
            point = Counter(possibility)[team]*2
            pt[team] += point

        all_details = sorted(pt.items(),key=lambda x:(-x[-1],-nrr[x[0]]))
        all_teams = list(zip(*all_details))[0]

        top4 = all_details[:4]
        top4_teams = list(zip(*top4))[0]
        top8_teams = all_teams[:8]
        fourth_team = top4_teams[-1]
        first_team = top4_teams[0]

        test = (CASE in top8_teams)
        #test = (CASE in top4_teams)
        #if test and CASE=='CSK':print(possibility)
        if test and CASE=='Australia':all_possibilities += [possibility]
        test_count += 1 if test else 0
        for team,total_point in top4:
            if test:
                #print(f'{team:<4}: {total_point}')
                pass
        if test:
            pass
            #print()
        #print(*possibility,sep=',')
    value = (test_count/count)*100
    cprint(f'{CASE:<4}: {value}%', "green" if value>50 else "yellow" if 40<value<=50 else 'red')
winners = [max(Counter(lst).most_common(),key=lambda x:x[-1])[0] for lst in zip(*all_possibilities)]
print()
for winner,matchup in zip(winners,matches):
    cprint(f'{" vs ".join(matchup):<30}',color="yellow",end="\t")
    cprint(winner,"green")