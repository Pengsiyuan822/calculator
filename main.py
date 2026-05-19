from agent import GameStatsAgent
from tools import ALL_TOOLS

def main():
    print("=== 🎮 游戏战绩统计看板智能体启动 ===")
    print("============================================\n")
    
    agent = GameStatsAgent(name="战绩统计助手")
    
    for tool in ALL_TOOLS:
        agent.register_tool(tool)
        print(f"已注册工具: {tool.name}")
    
    print(f"\n欢迎使用 {agent.name}！")
    print("============================================\n")
    
    while True:
        user_input = input("🎯 请输入您想查看的内容（输入 'exit' 退出，输入 'help' 查看帮助）：\n你: ")
        
        if user_input.lower() == 'exit':
            print(f"\n{agent.name}: 感谢使用游戏战绩统计看板！再见！👋")
            break
        
        if user_input.lower() == 'help':
            help_text = """
📖 帮助信息

可用命令：
- 看板 / 总览 / 概览     - 查看战绩统计看板总览
- 胜率 / 胜率统计        - 查看胜率分布图表
- KDA / 击杀 / 死亡 / 助攻 - 查看KDA统计图表
- 对局 / 历史 / 记录     - 查看最近对局记录
- 模式 / 排位 / 匹配     - 查看各模式统计
- 英雄 / 常用           - 查看常用英雄统计
- 筛选 / 过滤           - 按条件筛选战绩
- help                  - 显示此帮助信息
- exit                  - 退出程序
            """
            print(help_text)
            continue
        
        response = agent.chat(user_input)
        print(f"\n{agent.name}:")
        print(response)
        print("\n" + "="*60 + "\n")

if __name__ == "__main__":
    main()