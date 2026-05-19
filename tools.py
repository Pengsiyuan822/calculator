import os
import json
import datetime
from typing import Any
from agent import Tool

def get_current_time() -> str:
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def get_weather(city: str) -> str:
    mock_weather = {
        "北京": {"temperature": "25°C", "condition": "晴天", "wind": "东北风3级"},
        "上海": {"temperature": "28°C", "condition": "多云", "wind": "东南风2级"},
        "广州": {"temperature": "32°C", "condition": "小雨", "wind": "南风4级"},
        "深圳": {"temperature": "30°C", "condition": "阴天", "wind": "东风2级"},
        "杭州": {"temperature": "26°C", "condition": "晴转多云", "wind": "西北风3级"}
    }
    return mock_weather.get(city, {"temperature": "未知", "condition": "未知", "wind": "未知"})

def calculate(expression: str) -> float:
    import math
    try:
        return eval(expression)
    except Exception as e:
        return f"计算错误: {str(e)}"

def list_files(directory: str = ".") -> list:
    try:
        return os.listdir(directory)
    except Exception as e:
        return f"错误: {str(e)}"

def write_file(file_path: str, content: str) -> str:
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        return f"文件已成功写入: {file_path}"
    except Exception as e:
        return f"写入失败: {str(e)}"

def read_file(file_path: str) -> str:
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        return f"读取失败: {str(e)}"

def search_web(query: str) -> str:
    return f"模拟搜索结果: '{query}' 的搜索结果摘要..."

def translate(text: str, target_language: str = "中文") -> str:
    translations = {
        "hello": {"中文": "你好", "英文": "hello", "日文": "こんにちは"},
        "world": {"中文": "世界", "英文": "world", "日文": "世界"},
        "thank you": {"中文": "谢谢", "英文": "thank you", "日文": "ありがとう"},
        "goodbye": {"中文": "再见", "英文": "goodbye", "日文": "さようなら"}
    }
    return translations.get(text.lower(), {}).get(target_language, f"无法翻译: {text}")

TIME_TOOL = Tool(
    name="get_current_time",
    description="获取当前时间",
    parameters={},
    function=get_current_time
)

WEATHER_TOOL = Tool(
    name="get_weather",
    description="获取指定城市的天气信息",
    parameters={"city": "城市名称"},
    function=get_weather
)

CALCULATOR_TOOL = Tool(
    name="calculate",
    description="执行数学计算",
    parameters={"expression": "数学表达式"},
    function=calculate
)

FILE_LIST_TOOL = Tool(
    name="list_files",
    description="列出指定目录下的文件",
    parameters={"directory": "目录路径，默认为当前目录"},
    function=list_files
)

FILE_WRITE_TOOL = Tool(
    name="write_file",
    description="写入内容到指定文件",
    parameters={"file_path": "文件路径", "content": "文件内容"},
    function=write_file
)

FILE_READ_TOOL = Tool(
    name="read_file",
    description="读取指定文件的内容",
    parameters={"file_path": "文件路径"},
    function=read_file
)

WEB_SEARCH_TOOL = Tool(
    name="search_web",
    description="在网络上搜索信息",
    parameters={"query": "搜索关键词"},
    function=search_web
)

TRANSLATE_TOOL = Tool(
    name="translate",
    description="翻译文本到指定语言",
    parameters={"text": "要翻译的文本", "target_language": "目标语言，默认为中文"},
    function=translate
)

from game_data import (
    SIMULATED_RECORDS,
    get_player_stats,
    filter_records,
    get_stats_by_mode,
    get_stats_by_hero,
    GAME_MODES,
    MAPS,
    HEROES
)

def get_overall_stats() -> dict:
    return get_player_stats(SIMULATED_RECORDS).__dict__

def get_win_rate_chart() -> str:
    stats = get_player_stats(SIMULATED_RECORDS)
    win_rate = stats.win_rate
    bar_length = 50
    win_bar = "█" * int(win_rate / 2)
    loss_bar = "░" * (bar_length - int(win_rate / 2))
    
    chart = f"""
胜率统计图表
═══════════════════════════════════════════════════

总对局数: {stats.total_matches} 场
胜利: {stats.wins} 场 | 失败: {stats.losses} 场

胜率: {win_rate}%
[{win_bar}{loss_bar}]
    """
    return chart.strip()

def get_match_history(limit: int = 10) -> str:
    records = SIMULATED_RECORDS[:limit]
    header = f"{'日期':<20} {'模式':<8} {'英雄':<6} {'K/D/A':<12} {'结果':<4}"
    separator = "-" * 60
    rows = []
    
    for record in records:
        date = record.date.split()[0]
        kda = f"{record.kills}/{record.deaths}/{record.assists}"
        result = "胜利" if record.result == "胜利" else "失败"
        result = f"[胜利]" if record.result == "胜利" else f"[失败]"
        rows.append(f"{date:<20} {record.game_mode:<8} {record.hero:<6} {kda:<12} {result:<4}")
    
    return "\n".join([header, separator] + rows)

def get_filtered_records(
    game_mode: str = None,
    map_name: str = None,
    hero: str = None,
    result: str = None
) -> str:
    filtered = filter_records(
        SIMULATED_RECORDS,
        game_mode=game_mode if game_mode != "" else None,
        map_name=map_name if map_name != "" else None,
        hero=hero if hero != "" else None,
        result=result if result != "" else None
    )
    
    if not filtered:
        return "没有找到匹配的战绩记录"
    
    stats = get_player_stats(filtered)
    header = f"筛选结果: 共 {len(filtered)} 场对局"
    separator = "═" * 50
    stats_str = f"""
总场次: {stats.total_matches} | 胜利: {stats.wins} | 失败: {stats.losses}
胜率: {stats.win_rate}% | KDA: {stats.total_kills}/{stats.total_deaths}/{stats.total_assists}
    """
    
    return "\n".join([header, separator, stats_str.strip()])

def get_mode_stats() -> str:
    mode_stats = get_stats_by_mode(SIMULATED_RECORDS)
    lines = ["各模式统计:"]
    
    for mode, stats in mode_stats.items():
        lines.append(f"  {mode}:")
        lines.append(f"    场次: {stats.total_matches} | 胜率: {stats.win_rate}%")
        lines.append(f"    KDA: {stats.total_kills}/{stats.total_deaths}/{stats.total_assists}")
    
    return "\n".join(lines)

def get_hero_stats(limit: int = 5) -> str:
    hero_stats = get_stats_by_hero(SIMULATED_RECORDS, limit)
    header = f"{'英雄':<6} {'场次':<4} {'胜率':<6} {'K/D/A':<12}"
    separator = "-" * 40
    rows = []
    
    for stats in hero_stats:
        kda = f"{stats['avg_kills']}/{stats['avg_deaths']}/{stats['avg_assists']}"
        rows.append(f"{stats['hero']:<6} {stats['matches']:<4} {stats['win_rate']:<6}% {kda:<12}")
    
    return "\n".join([header, separator] + rows)

def get_kda_chart() -> str:
    stats = get_player_stats(SIMULATED_RECORDS)
    max_val = max(stats.total_kills, stats.total_deaths, stats.total_assists)
    bar_length = 30
    
    if max_val == 0:
        return "暂无数据"
    
    kill_bar = "█" * int((stats.total_kills / max_val) * bar_length)
    death_bar = "█" * int((stats.total_deaths / max_val) * bar_length)
    assist_bar = "█" * int((stats.total_assists / max_val) * bar_length)
    
    chart = f"""
KDA统计图表
═══════════════════════════════════════════════════

击杀: {stats.total_kills} [{kill_bar}]
死亡: {stats.total_deaths} [{death_bar}]
助攻: {stats.total_assists} [{assist_bar}]

KDA比值: {stats.total_kills + stats.total_assists}/{stats.total_deaths if stats.total_deaths > 0 else 1:.1f}
    """
    return chart.strip()

def get_available_filters() -> dict:
    return {
        "game_modes": GAME_MODES,
        "maps": MAPS,
        "heroes": HEROES,
        "results": ["胜利", "失败"]
    }

GAME_STATS_TOOL = Tool(
    name="get_overall_stats",
    description="获取玩家总体游戏战绩统计",
    parameters={},
    function=get_overall_stats
)

WIN_RATE_CHART_TOOL = Tool(
    name="get_win_rate_chart",
    description="获取胜率统计图表",
    parameters={},
    function=get_win_rate_chart
)

MATCH_HISTORY_TOOL = Tool(
    name="get_match_history",
    description="获取最近对局历史记录",
    parameters={"limit": "返回的对局数量，默认10"},
    function=get_match_history
)

FILTERED_RECORDS_TOOL = Tool(
    name="get_filtered_records",
    description="根据条件筛选战绩记录",
    parameters={
        "game_mode": "游戏模式（排位赛/匹配赛/娱乐模式/锦标赛）",
        "map_name": "地图名称",
        "hero": "英雄名称",
        "result": "比赛结果（胜利/失败）"
    },
    function=get_filtered_records
)

MODE_STATS_TOOL = Tool(
    name="get_mode_stats",
    description="获取各游戏模式的统计数据",
    parameters={},
    function=get_mode_stats
)

HERO_STATS_TOOL = Tool(
    name="get_hero_stats",
    description="获取常用英雄统计数据",
    parameters={"limit": "返回的英雄数量，默认5"},
    function=get_hero_stats
)

KDA_CHART_TOOL = Tool(
    name="get_kda_chart",
    description="获取KDA统计图表",
    parameters={},
    function=get_kda_chart
)

AVAILABLE_FILTERS_TOOL = Tool(
    name="get_available_filters",
    description="获取可用的筛选条件列表",
    parameters={},
    function=get_available_filters
)

def get_dashboard_view() -> str:
    stats = get_player_stats(SIMULATED_RECORDS)
    
    card_style = {
        "border": "╔═══════════════════════════════════════════════════╗\n",
        "border_mid": "╠═══════════════════════════════════════════════════╣\n",
        "border_bottom": "╚═══════════════════════════════════════════════════╝",
        "header": "║ 【游戏战绩统计看板】",
        "divider": "═" * 50
    }
    
    win_rate_color = "🟢" if stats.win_rate >= 50 else "🟡" if stats.win_rate >= 40 else "🔴"
    
    cards = f"""
{card_style['border']}
{card_style['header']}
{card_style['border_mid']}
║  玩家战绩概览                                        ║
{card_style['border_mid']}
║                                                     ║
║    🎮 总场次 : {stats.total_matches:>6} 场          ║
║    🏆 胜利   : {stats.wins:>6} 场          ║
║    💀 失败   : {stats.losses:>6} 场          ║
║    {win_rate_color} 胜率   : {stats.win_rate:>5.1f}%           ║
║                                                     ║
{card_style['border_bottom']}

{card_style['border']}
║  核心数据统计                                        ║
{card_style['border_mid']}
║                                                     ║
║    ⚔️ 击杀 : {stats.total_kills:>6}              ║
║    💔 死亡 : {stats.total_deaths:>6}              ║
║    🤝 助攻 : {stats.total_assists:>6}              ║
║                                                     ║
║    📊 KDA  : {(stats.total_kills + stats.total_assists) / (stats.total_deaths if stats.total_deaths > 0 else 1):>5.2f}              ║
║                                                     ║
{card_style['border_bottom']}

{card_style['border']}
║  游戏偏好                                            ║
{card_style['border_mid']}
║                                                     ║
║    ⭐ 常用英雄 : {stats.favorite_hero:>15}       ║
║    ⏱️ 平均时长 : {stats.avg_duration:>5.1f} 分钟     ║
║    📈 平均得分 : {stats.avg_score:>6.1f}           ║
║                                                     ║
{card_style['border_bottom']}
    """
    
    return cards.strip()

def get_win_rate_chart_visual() -> str:
    stats = get_player_stats(SIMULATED_RECORDS)
    win_rate = stats.win_rate
    bar_length = 40
    
    win_blocks = int((win_rate / 100) * bar_length)
    loss_blocks = bar_length - win_blocks
    
    win_bar = "🟩" * win_blocks
    loss_bar = "🟥" * loss_blocks
    
    chart = f"""
╔════════════════════════════════════════════════════════════╗
║                    胜率分布图表                            ║
╠════════════════════════════════════════════════════════════╣
║                                                            ║
║  总对局: {stats.total_matches:>3} 场     胜利: {stats.wins:>3} 场     失败: {stats.losses:>3} 场     ║
║                                                            ║
║  胜率: {win_rate:>5.1f}%                                   ║
║                                                            ║
║  [{win_bar}{loss_bar}]                                     ║
║    0%                    50%                    100%      ║
║                                                            ║
╚════════════════════════════════════════════════════════════╝
    """
    return chart.strip()

def get_kda_chart_visual() -> str:
    stats = get_player_stats(SIMULATED_RECORDS)
    max_val = max(stats.total_kills, stats.total_deaths, stats.total_assists, 1)
    bar_length = 25
    
    kill_bar = "⚔️" * int((stats.total_kills / max_val) * bar_length)
    death_bar = "💔" * int((stats.total_deaths / max_val) * bar_length)
    assist_bar = "🤝" * int((stats.total_assists / max_val) * bar_length)
    
    chart = f"""
╔════════════════════════════════════════════════════════════╗
║                      KDA 统计图表                          ║
╠════════════════════════════════════════════════════════════╣
║                                                            ║
║  ⚔️ 击杀 [{kill_bar}] {stats.total_kills:>4}              ║
║                                                            ║
║  💔 死亡 [{death_bar}] {stats.total_deaths:>4}              ║
║                                                            ║
║  🤝 助攻 [{assist_bar}] {stats.total_assists:>4}              ║
║                                                            ║
║  📊 KDA比值: {(stats.total_kills + stats.total_assists) / (stats.total_deaths if stats.total_deaths > 0 else 1):>5.2f}          ║
║                                                            ║
╚════════════════════════════════════════════════════════════╝
    """
    return chart.strip()

def get_match_history_visual(limit: int = 8) -> str:
    records = SIMULATED_RECORDS[:limit]
    
    header = f"""
╔══════════════════════════════════════════════════════════════════════╗
║                        最近对局记录                                  ║
╠══════════════════════════════════════════════════════════════════════╣
║  日期               模式      英雄    K/D/A        结果              ║
╠══════════════════════════════════════════════════════════════════════╣
"""
    
    rows = []
    for record in records:
        date = record.date.split()[0]
        kda = f"{record.kills}/{record.deaths}/{record.assists}"
        result_icon = "🏆" if record.result == "胜利" else "💀"
        result_text = "胜利" if record.result == "胜利" else "失败"
        
        row = f"║  {date}    {record.game_mode:^8}  {record.hero:^6}  {kda:^10}  {result_icon} {result_text:<6}    ║"
        rows.append(row)
    
    footer = "╚══════════════════════════════════════════════════════════════════════╝"
    
    return header + "\n".join(rows) + "\n" + footer

def get_mode_stats_visual() -> str:
    mode_stats = get_stats_by_mode(SIMULATED_RECORDS)
    
    header = """
╔════════════════════════════════════════════════════════════╗
║                    各模式胜率统计                          ║
╠════════════════════════════════════════════════════════════╣
"""
    
    rows = []
    for mode, stats in mode_stats.items():
        bar_length = 20
        win_rate = stats.win_rate
        bar = "█" * int((win_rate / 100) * bar_length)
        
        row = f"""
║  {mode:^10}  ║
║    🎮 场次: {stats.total_matches:>3} 场                    ║
║    📊 胜率: {win_rate:>5.1f}% [{bar}]                      ║
║    ⚔️ KDA: {stats.total_kills}/{stats.total_deaths}/{stats.total_assists}  ║
"""
        rows.append(row)
    
    footer = "╚════════════════════════════════════════════════════════════╝"
    
    return header + "\n".join(rows) + footer

DASHBOARD_TOOL = Tool(
    name="get_dashboard_view",
    description="获取美观的战绩统计看板总览视图",
    parameters={},
    function=get_dashboard_view
)

WIN_RATE_VISUAL_TOOL = Tool(
    name="get_win_rate_chart_visual",
    description="获取可视化胜率分布图表",
    parameters={},
    function=get_win_rate_chart_visual
)

KDA_VISUAL_TOOL = Tool(
    name="get_kda_chart_visual",
    description="获取可视化KDA统计图表",
    parameters={},
    function=get_kda_chart_visual
)

MATCH_HISTORY_VISUAL_TOOL = Tool(
    name="get_match_history_visual",
    description="获取可视化对局历史记录",
    parameters={"limit": "返回的对局数量，默认8"},
    function=get_match_history_visual
)

MODE_STATS_VISUAL_TOOL = Tool(
    name="get_mode_stats_visual",
    description="获取可视化各模式统计图表",
    parameters={},
    function=get_mode_stats_visual
)

ALL_TOOLS = [
    TIME_TOOL,
    WEATHER_TOOL,
    CALCULATOR_TOOL,
    FILE_LIST_TOOL,
    FILE_WRITE_TOOL,
    FILE_READ_TOOL,
    WEB_SEARCH_TOOL,
    TRANSLATE_TOOL,
    GAME_STATS_TOOL,
    WIN_RATE_CHART_TOOL,
    MATCH_HISTORY_TOOL,
    FILTERED_RECORDS_TOOL,
    MODE_STATS_TOOL,
    HERO_STATS_TOOL,
    KDA_CHART_TOOL,
    AVAILABLE_FILTERS_TOOL,
    DASHBOARD_TOOL,
    WIN_RATE_VISUAL_TOOL,
    KDA_VISUAL_TOOL,
    MATCH_HISTORY_VISUAL_TOOL,
    MODE_STATS_VISUAL_TOOL
]