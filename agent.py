import json
import time
from typing import List, Dict, Any, Optional, Callable
from dataclasses import dataclass
from enum import Enum

class AgentState(Enum):
    IDLE = "idle"
    THINKING = "thinking"
    EXECUTING = "executing"
    FINISHED = "finished"
    ERROR = "error"

@dataclass
class Message:
    role: str
    content: str
    timestamp: float = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = time.time()

@dataclass
class ToolResult:
    tool_name: str
    success: bool
    result: Any
    error: Optional[str] = None

@dataclass
class Tool:
    name: str
    description: str
    parameters: Dict[str, str]
    function: Callable[..., Any]

class Memory:
    def __init__(self):
        self.short_term: List[Message] = []
        self.long_term: List[Dict[str, Any]] = []
    
    def add_message(self, role: str, content: str):
        self.short_term.append(Message(role=role, content=content))
    
    def get_context(self, limit: int = 10) -> List[Message]:
        return self.short_term[-limit:]
    
    def save_to_long_term(self, key: str, value: Any):
        self.long_term.append({
            "key": key,
            "value": value,
            "timestamp": time.time()
        })
    
    def search_long_term(self, query: str) -> List[Dict[str, Any]]:
        results = []
        for item in self.long_term:
            if query.lower() in str(item["value"]).lower():
                results.append(item)
        return results

class Agent:
    def __init__(self, name: str = "SmartAgent"):
        self.name = name
        self.state = AgentState.IDLE
        self.memory = Memory()
        self.tools: Dict[str, Tool] = {}
        self.system_prompt = """
        You are a helpful AI assistant. You have access to various tools.
        When you need to answer questions or complete tasks, you can:
        1. Use your internal knowledge directly
        2. Call available tools to get information
        3. Combine multiple tools for complex tasks
        
        Always provide clear, concise, and helpful responses.
        """

class GameStatsAgent(Agent):
    def __init__(self, name: str = "GameStatsAgent"):
        super().__init__(name)
        self.system_prompt = """
        你是一个游戏战绩统计看板智能体，专门用于展示和分析游戏战绩数据。
        
        可用功能：
        1. 📊 战绩看板总览 - 获取美观的战绩统计卡片布局
        2. 📈 胜率统计图表 - 可视化胜率分布
        3. ⚔️ KDA统计图表 - 击杀/死亡/助攻数据展示
        4. 🎮 对局历史记录 - 最近比赛记录列表
        5. 🏆 各模式统计 - 不同游戏模式的胜率分析
        6. ⭐ 英雄统计 - 常用英雄数据
        7. 🔍 战绩筛选 - 根据条件筛选战绩
        
        当用户请求查看战绩统计时，使用相应的工具获取数据并以美观的方式展示。
        支持的游戏模式：排位赛、匹配赛、娱乐模式、锦标赛
        支持的地图：召唤师峡谷、扭曲丛林、嚎哭深渊、极地大乱斗、云顶之弈
        支持的英雄：盖伦、赵信、亚索、薇恩、盲僧、劫、狐狸、拉克丝、诺手、德莱文
        
        响应格式：
        - 使用中文自然语言回复
        - 对于可视化图表，直接输出工具返回的内容
        - 保持回答简洁、清晰、美观
        """
    
    def show_dashboard(self) -> str:
        return self.call_tool("get_dashboard_view").result
    
    def show_win_rate_chart(self) -> str:
        return self.call_tool("get_win_rate_chart_visual").result
    
    def show_kda_chart(self) -> str:
        return self.call_tool("get_kda_chart_visual").result
    
    def show_match_history(self, limit: int = 8) -> str:
        return self.call_tool("get_match_history_visual", limit=limit).result
    
    def show_mode_stats(self) -> str:
        return self.call_tool("get_mode_stats_visual").result
    
    def show_hero_stats(self, limit: int = 5) -> str:
        return self.call_tool("get_hero_stats", limit=limit).result
    
    def filter_records(self, **kwargs) -> str:
        return self.call_tool("get_filtered_records", **kwargs).result
    
    def think(self, prompt: str) -> str:
        self.state = AgentState.THINKING
        self.memory.add_message(role="user", content=prompt)
        
        if "看板" in prompt or "总览" in prompt or "概览" in prompt:
            result = self.show_dashboard()
        elif "胜率" in prompt or "胜率统计" in prompt:
            result = self.show_win_rate_chart()
        elif "KDA" in prompt or "击杀" in prompt or "死亡" in prompt or "助攻" in prompt:
            result = self.show_kda_chart()
        elif "对局" in prompt or "历史" in prompt or "记录" in prompt:
            result = self.show_match_history()
        elif "模式" in prompt or "排位" in prompt or "匹配" in prompt:
            result = self.show_mode_stats()
        elif "英雄" in prompt or "常用" in prompt:
            result = self.show_hero_stats()
        elif "筛选" in prompt or "过滤" in prompt:
            result = "请告诉我筛选条件，例如：游戏模式、地图、英雄、比赛结果等"
        else:
            result = f"""
欢迎使用游戏战绩统计看板！🎮

我可以为您提供以下服务：

📊 战绩看板总览 - 查看完整的战绩统计卡片
📈 胜率统计图表 - 查看胜率分布可视化
⚔️ KDA统计图表 - 查看击杀/死亡/助攻数据
🎮 对局历史记录 - 查看最近比赛记录
🏆 各模式统计 - 查看不同游戏模式的胜率
⭐ 英雄统计 - 查看常用英雄数据
🔍 战绩筛选 - 根据条件筛选战绩

请告诉我您想查看什么？
            """.strip()
        
        self.memory.add_message(role="assistant", content=result)
        self.state = AgentState.FINISHED
        
        return result
    
    def register_tool(self, tool: Tool):
        self.tools[tool.name] = tool
    
    def list_tools(self) -> List[str]:
        return list(self.tools.keys())
    
    def call_tool(self, tool_name: str, **kwargs) -> ToolResult:
        if tool_name not in self.tools:
            return ToolResult(tool_name=tool_name, success=False, result=None, error="Tool not found")
        
        try:
            self.state = AgentState.EXECUTING
            tool = self.tools[tool_name]
            result = tool.function(**kwargs)
            return ToolResult(tool_name=tool_name, success=True, result=result)
        except Exception as e:
            return ToolResult(tool_name=tool_name, success=False, result=None, error=str(e))
        finally:
            self.state = AgentState.IDLE
    
    def think(self, prompt: str) -> str:
        self.state = AgentState.THINKING
        self.memory.add_message(role="user", content=prompt)
        
        context = self.memory.get_context()
        context_str = "\n".join([f"{m.role}: {m.content}" for m in context])
        
        thinking = f"""
        [SYSTEM PROMPT]
        {self.system_prompt}
        
        [AVAILABLE TOOLS]
        {self._format_tools()}
        
        [CONVERSATION HISTORY]
        {context_str}
        
        [CURRENT TASK]
        {prompt}
        
        [THINKING]
        Analyzing the current task...
        """
        
        response = self._generate_response(thinking)
        self.memory.add_message(role="assistant", content=response)
        self.state = AgentState.FINISHED
        
        return response
    
    def _format_tools(self) -> str:
        if not self.tools:
            return "No tools available"
        
        tool_descriptions = []
        for name, tool in self.tools.items():
            params = ", ".join([f"{k}: {v}" for k, v in tool.parameters.items()])
            tool_descriptions.append(f"- {name}: {tool.description} (params: {params})")
        
        return "\n".join(tool_descriptions)
    
    def _generate_response(self, thinking: str) -> str:
        return f"我已分析您的请求：'{thinking.split('[CURRENT TASK]')[1].split('[THINKING]')[0].strip()}'。\n\n这是一个智能体响应。我可以：\n\n1. 直接回答您的问题\n2. 使用可用的工具获取信息\n\n当前可用工具：{', '.join(self.list_tools()) if self.tools else '无'}\n\n如需使用工具，请告诉我具体需求！"
    
    def chat(self, message: str) -> str:
        return self.think(message)
    
    def save_memory(self, file_path: str):
        data = {
            "short_term": [{"role": m.role, "content": m.content, "timestamp": m.timestamp} for m in self.memory.short_term],
            "long_term": self.memory.long_term
        }
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def load_memory(self, file_path: str):
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        self.memory.short_term = [Message(**m) for m in data["short_term"]]
        self.memory.long_term = data["long_term"]