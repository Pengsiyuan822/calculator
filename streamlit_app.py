import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from game_data import (
    SIMULATED_RECORDS,
    get_player_stats,
    get_stats_by_mode,
    get_stats_by_hero,
    filter_records,
    GAME_MODES,
    MAPS,
    HEROES
)

st.set_page_config(
    page_title="游戏战绩统计看板",
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="expanded"
)

def apply_game_style():
    st.markdown("""
    <style>
    .main {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
        min-height: 100vh;
    }
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #16213e 0%, #0f3460 100%);
    }
    .card {
        background: rgba(255, 255, 255, 0.05);
        border-radius: 12px;
        padding: 20px;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    .stat-value {
        font-size: 2.5rem;
        font-weight: bold;
        color: #00ff88;
    }
    .stat-label {
        font-size: 0.9rem;
        color: rgba(255, 255, 255, 0.6);
        margin-top: 5px;
    }
    .win-rate-good {
        color: #00ff88;
    }
    .win-rate-medium {
        color: #ffaa00;
    }
    .win-rate-bad {
        color: #ff4444;
    }
    .hero-name {
        font-weight: bold;
        color: #00d4ff;
    }
    </style>
    """, unsafe_allow_html=True)

def main():
    apply_game_style()
    
    st.sidebar.image("https://neeko-copilot.bytedance.net/api/text_to_image?prompt=game%20esports%20logo%20with%20neon%20style%20dark%20background&image_size=square", width=150)
    st.sidebar.title("🎮 战绩统计看板")
    st.sidebar.markdown("---")
    
    menu_options = ["🏠 首页看板", "📈 胜率统计", "⚔️ KDA分析", "🎮 对局记录", "⭐ 英雄统计"]
    selected_menu = st.sidebar.selectbox("选择功能", menu_options)
    
    st.sidebar.markdown("---")
    st.sidebar.subheader("🔍 筛选条件")
    selected_mode = st.sidebar.selectbox("游戏模式", ["全部"] + GAME_MODES)
    selected_hero = st.sidebar.selectbox("英雄", ["全部"] + HEROES)
    selected_result = st.sidebar.selectbox("比赛结果", ["全部", "胜利", "失败"])
    
    filtered_records = SIMULATED_RECORDS
    if selected_mode != "全部":
        filtered_records = filter_records(filtered_records, game_mode=selected_mode)
    if selected_hero != "全部":
        filtered_records = filter_records(filtered_records, hero=selected_hero)
    if selected_result != "全部":
        filtered_records = filter_records(filtered_records, result=selected_result)
    
    stats = get_player_stats(filtered_records)
    
    if selected_menu == "🏠 首页看板":
        show_dashboard(stats)
    elif selected_menu == "📈 胜率统计":
        show_win_rate_chart(filtered_records)
    elif selected_menu == "⚔️ KDA分析":
        show_kda_chart(filtered_records)
    elif selected_menu == "🎮 对局记录":
        show_match_history(filtered_records)
    elif selected_menu == "⭐ 英雄统计":
        show_hero_stats(filtered_records)

def show_dashboard(stats):
    st.title("🏠 战绩总览")
    st.markdown("---")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown(f'<div class="stat-value">{stats.total_matches}</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="stat-label">总对局数</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown(f'<div class="stat-value" style="color: #00ff88;">{stats.wins}</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="stat-label">胜利场数</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col3:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown(f'<div class="stat-value" style="color: #ff4444;">{stats.losses}</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="stat-label">失败场数</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col4:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        win_rate_color = "win-rate-good" if stats.win_rate >= 50 else "win-rate-medium" if stats.win_rate >= 40 else "win-rate-bad"
        st.markdown(f'<div class="stat-value {win_rate_color}">{stats.win_rate}%</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="stat-label">胜率</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    col5, col6 = st.columns(2)
    
    with col5:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("⚔️ 核心数据")
        kda_ratio = (stats.total_kills + stats.total_assists) / (stats.total_deaths if stats.total_deaths > 0 else 1)
        st.metric("击杀", stats.total_kills)
        st.metric("死亡", stats.total_deaths)
        st.metric("助攻", stats.total_assists)
        st.metric("KDA比值", f"{kda_ratio:.2f}")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col6:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("🎯 游戏偏好")
        st.markdown(f"**常用英雄:** <span class='hero-name'>{stats.favorite_hero}</span>", unsafe_allow_html=True)
        st.markdown(f"**平均时长:** {stats.avg_duration:.1f} 分钟")
        st.markdown(f"**平均得分:** {stats.avg_score:.1f}")
        
        mode_stats = get_stats_by_mode(SIMULATED_RECORDS)
        mode_df = pd.DataFrame([
            {"模式": mode, "胜率": stats.win_rate, "场次": stats.total_matches}
            for mode, stats in mode_stats.items()
        ])
        
        fig = px.pie(mode_df, values='场次', names='模式', title='模式分布',
                     color_discrete_sequence=['#00ff88', '#00d4ff', '#ffaa00', '#ff4444'])
        fig.update_layout(showlegend=True, paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

def show_win_rate_chart(records):
    st.title("📈 胜率统计")
    st.markdown("---")
    
    stats = get_player_stats(records)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("胜率概览")
        fig = go.Figure(go.Indicator(
            mode = "gauge+number",
            value = stats.win_rate,
            domain = {'x': [0, 1], 'y': [0, 1]},
            title = {'text': "胜率"},
            gauge = {
                'axis': {'range': [0, 100]},
                'bar': {'color': "#00ff88"},
                'steps': [
                    {'range': [0, 40], 'color': "#ff4444"},
                    {'range': [40, 50], 'color': "#ffaa00"},
                    {'range': [50, 100], 'color': "#00ff88"}
                ]
            }
        ))
        fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', height=300)
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("胜负分布")
        fig = px.bar(
            x=["胜利", "失败"],
            y=[stats.wins, stats.losses],
            color=["#00ff88", "#ff4444"],
            labels={'x': '结果', 'y': '场次'}
        )
        fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("各模式胜率对比")
    mode_stats = get_stats_by_mode(records)
    mode_df = pd.DataFrame([
        {"模式": mode, "胜率": stats.win_rate, "场次": stats.total_matches, "KDA": f"{stats.total_kills}/{stats.total_deaths}/{stats.total_assists}"}
        for mode, stats in mode_stats.items()
    ])
    
    fig = px.bar(mode_df, x='模式', y='胜率', color='胜率',
                 color_continuous_scale=['#ff4444', '#ffaa00', '#00ff88'],
                 labels={'胜率': '胜率 (%)'})
    fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(mode_df, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

def show_kda_chart(records):
    st.title("⚔️ KDA分析")
    st.markdown("---")
    
    stats = get_player_stats(records)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("KDA统计")
        kda_data = pd.DataFrame({
            '类型': ['击杀', '死亡', '助攻'],
            '数量': [stats.total_kills, stats.total_deaths, stats.total_assists],
            '颜色': ['#00ff88', '#ff4444', '#00d4ff']
        })
        
        fig = px.bar(kda_data, x='类型', y='数量', color='颜色',
                     color_discrete_map={'#00ff88': '#00ff88', '#ff4444': '#ff4444', '#00d4ff': '#00d4ff'})
        fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("KDA比值")
        kda_ratio = (stats.total_kills + stats.total_assists) / (stats.total_deaths if stats.total_deaths > 0 else 1)
        
        fig = go.Figure(go.Indicator(
            mode = "number+gauge",
            value = kda_ratio,
            domain = {'x': [0, 1], 'y': [0, 1]},
            title = {'text': "KDA"},
            gauge = {
                'axis': {'range': [0, 10]},
                'bar': {'color': "#00d4ff"},
                'steps': [
                    {'range': [0, 2], 'color': "#ff4444"},
                    {'range': [2, 3], 'color': "#ffaa00"},
                    {'range': [3, 5], 'color': "#00ff88"},
                    {'range': [5, 10], 'color': "#00d4ff"}
                ]
            }
        ))
        fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', height=300)
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("最近10场KDA趋势")
    recent_records = records[:10]
    kda_trend = pd.DataFrame({
        '场次': [f'第{i+1}场' for i in range(len(recent_records))],
        '击杀': [r.kills for r in recent_records],
        '死亡': [r.deaths for r in recent_records],
        '助攻': [r.assists for r in recent_records]
    })
    
    fig = px.line(kda_trend, x='场次', y=['击杀', '死亡', '助攻'],
                  color_discrete_map={'击杀': '#00ff88', '死亡': '#ff4444', '助攻': '#00d4ff'})
    fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

def show_match_history(records):
    st.title("🎮 对局记录")
    st.markdown("---")
    
    st.markdown(f"共找到 **{len(records)}** 场对局记录")
    
    st.markdown('<div class="card">', unsafe_allow_html=True)
    for i, record in enumerate(records[:20], 1):
        result_color = "#00ff88" if record.result == "胜利" else "#ff4444"
        with st.expander(f"📅 {record.date} | {record.game_mode} | {record.hero} | <span style='color: {result_color}'>{record.result}</span>", expanded=False):
            col1, col2, col3 = st.columns(3)
            with col1:
                st.markdown(f"**地图:** {record.map_name}")
                st.markdown(f"**段位:** {record.rank}")
            with col2:
                st.markdown(f"**K/D/A:** {record.kills}/{record.deaths}/{record.assists}")
                duration_min = record.duration // 60
                duration_sec = record.duration % 60
                st.markdown(f"**时长:** {duration_min}:{duration_sec:02d}")
            with col3:
                st.markdown(f"**得分:** {record.score}")
                st.markdown(f"**匹配ID:** {record.match_id}")
    st.markdown('</div>', unsafe_allow_html=True)

def show_hero_stats(records):
    st.title("⭐ 英雄统计")
    st.markdown("---")
    
    hero_stats = get_stats_by_hero(records, limit=10)
    hero_df = pd.DataFrame(hero_stats)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("英雄场次分布")
        fig = px.pie(hero_df, values='matches', names='hero', title='英雄使用频率',
                     color_discrete_sequence=px.colors.sequential.Plasma)
        fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("英雄胜率排行")
        fig = px.bar(hero_df.sort_values('win_rate', ascending=False), 
                     x='hero', y='win_rate', color='win_rate',
                     color_continuous_scale=['#ff4444', '#ffaa00', '#00ff88'],
                     labels={'win_rate': '胜率 (%)'})
        fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("英雄详细数据")
    st.dataframe(hero_df, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

if __name__ == "__main__":
    main()