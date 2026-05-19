import json
import random
from dataclasses import dataclass
from typing import List, Dict, Optional
from datetime import datetime, timedelta

@dataclass
class GameRecord:
    match_id: str
    game_mode: str
    map_name: str
    result: str
    kills: int
    deaths: int
    assists: int
    score: int
    duration: int
    date: str
    hero: str
    rank: Optional[str] = None

@dataclass
class PlayerStats:
    total_matches: int
    wins: int
    losses: int
    win_rate: float
    total_kills: int
    total_deaths: int
    total_assists: int
    avg_score: float
    avg_duration: float
    favorite_hero: str

GAME_MODES = ["排位赛", "匹配赛", "娱乐模式", "锦标赛"]
MAPS = ["召唤师峡谷", "扭曲丛林", "嚎哭深渊", "极地大乱斗", "云顶之弈"]
HEROES = ["盖伦", "赵信", "亚索", "薇恩", "盲僧", "劫", "狐狸", "拉克丝", "诺手", "德莱文"]
RANKS = ["青铜", "白银", "黄金", "铂金", "钻石", "大师", "王者"]

def generate_match_id() -> str:
    return f"match_{random.randint(100000, 999999)}"

def generate_random_date(days_ago: int = 30) -> str:
    date = datetime.now() - timedelta(days=random.randint(0, days_ago))
    return date.strftime("%Y-%m-%d %H:%M:%S")

def generate_simulated_records(count: int = 50) -> List[GameRecord]:
    records = []
    for _ in range(count):
        result = "胜利" if random.random() < 0.55 else "失败"
        kills = random.randint(0, 30)
        deaths = random.randint(0, 20)
        assists = random.randint(0, 25)
        
        records.append(GameRecord(
            match_id=generate_match_id(),
            game_mode=random.choice(GAME_MODES),
            map_name=random.choice(MAPS),
            result=result,
            kills=kills,
            deaths=deaths,
            assists=assists,
            score=kills * 100 + assists * 50 + random.randint(100, 500),
            duration=random.randint(600, 3600),
            date=generate_random_date(),
            hero=random.choice(HEROES),
            rank=random.choice(RANKS)
        ))
    return sorted(records, key=lambda x: x.date, reverse=True)

SIMULATED_RECORDS = generate_simulated_records(100)

def get_player_stats(records: List[GameRecord]) -> PlayerStats:
    if not records:
        return PlayerStats(0, 0, 0, 0.0, 0, 0, 0, 0.0, 0.0, "")
    
    total_matches = len(records)
    wins = sum(1 for r in records if r.result == "胜利")
    losses = total_matches - wins
    win_rate = (wins / total_matches) * 100 if total_matches > 0 else 0
    
    total_kills = sum(r.kills for r in records)
    total_deaths = sum(r.deaths for r in records)
    total_assists = sum(r.assists for r in records)
    avg_score = sum(r.score for r in records) / total_matches
    avg_duration = sum(r.duration for r in records) / total_matches
    
    hero_counts = {}
    for r in records:
        hero_counts[r.hero] = hero_counts.get(r.hero, 0) + 1
    favorite_hero = max(hero_counts, key=hero_counts.get) if hero_counts else ""
    
    return PlayerStats(
        total_matches=total_matches,
        wins=wins,
        losses=losses,
        win_rate=round(win_rate, 1),
        total_kills=total_kills,
        total_deaths=total_deaths,
        total_assists=total_assists,
        avg_score=round(avg_score, 1),
        avg_duration=round(avg_duration / 60, 1),
        favorite_hero=favorite_hero
    )

def filter_records(
    records: List[GameRecord],
    game_mode: Optional[str] = None,
    map_name: Optional[str] = None,
    hero: Optional[str] = None,
    result: Optional[str] = None,
    date_start: Optional[str] = None,
    date_end: Optional[str] = None
) -> List[GameRecord]:
    filtered = records
    
    if game_mode:
        filtered = [r for r in filtered if r.game_mode == game_mode]
    if map_name:
        filtered = [r for r in filtered if r.map_name == map_name]
    if hero:
        filtered = [r for r in filtered if r.hero == hero]
    if result:
        filtered = [r for r in filtered if r.result == result]
    if date_start:
        filtered = [r for r in filtered if r.date >= date_start]
    if date_end:
        filtered = [r for r in filtered if r.date <= date_end]
    
    return filtered

def get_stats_by_mode(records: List[GameRecord]) -> Dict[str, PlayerStats]:
    modes = set(r.game_mode for r in records)
    stats_by_mode = {}
    for mode in modes:
        mode_records = [r for r in records if r.game_mode == mode]
        stats_by_mode[mode] = get_player_stats(mode_records)
    return stats_by_mode

def get_stats_by_hero(records: List[GameRecord], limit: int = 5) -> List[Dict[str, any]]:
    hero_records = {}
    for r in records:
        if r.hero not in hero_records:
            hero_records[r.hero] = []
        hero_records[r.hero].append(r)
    
    hero_stats = []
    for hero, records_list in hero_records.items():
        stats = get_player_stats(records_list)
        hero_stats.append({
            "hero": hero,
            "matches": stats.total_matches,
            "win_rate": stats.win_rate,
            "avg_kills": round(sum(r.kills for r in records_list) / len(records_list), 1),
            "avg_deaths": round(sum(r.deaths for r in records_list) / len(records_list), 1),
            "avg_assists": round(sum(r.assists for r in records_list) / len(records_list), 1)
        })
    
    return sorted(hero_stats, key=lambda x: x["matches"], reverse=True)[:limit]