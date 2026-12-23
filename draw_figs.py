# -*- coding: utf-8 -*-
"""生成六章所需的全部配图"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, FancyArrowPatch, Polygon, Ellipse, Rectangle
from matplotlib.font_manager import FontProperties
import numpy as np
import os

FONT = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
fp = FontProperties(fname=FONT)
plt.rcParams['axes.unicode_minus'] = False
OUT = '/root/.codebuddy/artifact/2f8a7d30-9c21-4f0b-1d97-ffcb8d63d000/keynote/img'
os.makedirs(OUT, exist_ok=True)

BLUE = '#2E5EAA'; LBLUE = '#DCE8F7'; GREEN = '#2E8B57'; LGREEN = '#DFF0E4'
ORANGE = '#D97A2B'; LORANGE = '#FBE8D3'; RED = '#C0392B'; LRED = '#F7DFDC'
PURPLE = '#6A4C93'; LPURPLE = '#E9E1F3'; GREY = '#5A6472'; LGREY = '#EEF1F5'


def t(ax, x, y, s, size=12, color='#222', weight='normal', ha='center', va='center', style='normal'):
    ax.text(x, y, s, fontproperties=fp, fontsize=size, color=color,
            fontweight=weight, ha=ha, va=va, fontstyle=style, zorder=5)


def rbox(ax, x, y, w, h, fc, ec='#888', rad=0.15, lw=1.4, ls='-'):
    p = FancyBboxPatch((x, y), w, h, boxstyle=f'round,pad=0.02,rounding_size={rad}',
                       linewidth=lw, edgecolor=ec, facecolor=fc, linestyle=ls, zorder=2)
    ax.add_patch(p); return p


def arrow(ax, x1, y1, x2, y2, color=GREY, lw=1.6, ls='-', style='-|>'):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style,
                                 mutation_scale=13, color=color, linewidth=lw,
                                 linestyle=ls, zorder=4))


def newfig(w, h, xlim=(0, 10), ylim=(0, 10)):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(*xlim); ax.set_ylim(*ylim); ax.axis('off')
    fig.patch.set_facecolor('white')
    return fig, ax


# ============ 图1-1 学习痛点场景示意图 ============
def fig_scene():
    fig, ax = newfig(10, 5.6, (0, 10), (0, 5.6))
    t(ax, 5, 5.25, '课堂速记痛点：信息在“记—理—用”三段中层层流失', 15, BLUE, 'bold')
    stages = [
        (0.4, '老师讲授', '信息密集\n语速快、例子多', LBLUE, BLUE),
        (3.5, '当堂记录', '来不及记\n顾此失彼', LORANGE, ORANGE),
        (6.6, '课后整理', '懒得回看\n笔记散乱', LRED, RED),
        (9.0, '期末复习', '等于重学\n重点难寻', LPURPLE, PURPLE),
    ]
    xs = [0.4, 3.5, 6.6, 9.0]
    for i, (x, title, desc, fc, ec) in enumerate(stages):
        w = 2.0 if i < 2 else 1.55
        rbox(ax, x, 1.7, w, 2.6, fc, ec, rad=0.2, lw=2)
        t(ax, x + w/2, 3.75, title, 13, ec, 'bold')
        t(ax, x + w/2, 2.75, desc, 10.5, '#333')
        # 流失标记
        t(ax, x + w/2, 1.15, ['↓ 约流失 20%', '↓ 约流失 45%', '↓ 约流失 60%', '↓ 仅剩约 10%'][i], 10, RED, 'bold')
    arrow(ax, 2.45, 3.0, 3.45, 3.0); arrow(ax, 5.55, 3.0, 6.55, 3.0); arrow(ax, 8.2, 3.0, 8.95, 3.0)
    t(ax, 5, 0.45, '“记了 = 没记”，复习成本被反复支付', 12.5, RED, 'bold')
    fig.savefig(f'{OUT}/fig1_scene.png', dpi=170, bbox_inches='tight'); plt.close(fig)


# ============ 图1-2 需求来源占比 ============
def fig_demand():
    fig, ax = plt.subplots(figsize=(8, 4.6))
    labels = ['笔记记不全', '课后不回看', '重点找不着', '资料太分散', '提问重复多', '复习无计划']
    vals = [78, 71, 66, 58, 49, 44]
    colors = [BLUE, '#3B6FB8', GREEN, '#3E9E72', ORANGE, PURPLE]
    bars = ax.barh(labels[::-1], vals[::-1], color=colors[::-1], height=0.62, zorder=3)
    for b, v in zip(bars, vals[::-1]):
        ax.text(v + 1.2, b.get_y() + b.get_height()/2, f'{v}%', va='center',
                fontproperties=fp, fontsize=11, color='#333')
    ax.set_xlim(0, 95); ax.grid(axis='x', alpha=0.25, zorder=0)
    for lab in ax.get_yticklabels(): lab.set_fontproperties(fp); lab.set_fontsize(11)
    ax.set_title('身边同学需求小调查（n=86，多选）', fontproperties=fp, fontsize=14, color=BLUE, pad=12)
    ax.spines[['top', 'right']].set_visible(False)
    fig.tight_layout(); fig.savefig(f'{OUT}/fig1_demand.png', dpi=170, bbox_inches='tight'); plt.close(fig)


# ============ 图2-1 用例图 ============
def fig_usecase():
    fig, ax = newfig(11, 6.6, (0, 11), (0, 6.6))
    t(ax, 5.5, 6.3, '课堂速记 AI 助手 —— 用例图', 15, BLUE, 'bold')
    # 系统边界
    rbox(ax, 2.6, 0.7, 6.0, 5.1, '#FAFCFF', BLUE, rad=0.05, lw=1.8, ls='--')
    t(ax, 5.6, 5.55, '《课堂速记 AI 助手》', 11.5, BLUE, 'bold')
    cases = [
        (4.0, 4.7, '录制课堂音频'), (4.0, 3.5, '语音转写与校对'), (4.0, 2.3, '生成结构化笔记'),
        (7.4, 4.7, '抽取重点与例题'), (7.4, 3.5, '生成复习卡片'), (7.4, 2.3, '知识库问答检索'),
        (5.7, 1.25, '管理班级知识库'),
    ]
    for x, y, name in cases:
        ax.add_patch(Ellipse((x, y), 2.15, 0.72, fc='white', ec=BLUE, lw=1.5, zorder=3))
        t(ax, x, y, name, 9.8, '#222')
    # 参与者
    def actor(x, y, name):
        ax.add_patch(Circle((x, y+0.42), 0.16, fc=LBLUE, ec=BLUE, lw=1.4, zorder=3))
        ax.plot([x, x], [y+0.26, y-0.1], color=BLUE, lw=1.6, zorder=3)
        ax.plot([x-0.22, x+0.22], [y+0.14, y+0.14], color=BLUE, lw=1.6, zorder=3)
        ax.plot([x, x-0.2], [y-0.1, y-0.42], color=BLUE, lw=1.6, zorder=3)
        ax.plot([x, x+0.2], [y-0.1, y-0.42], color=BLUE, lw=1.6, zorder=3)
        t(ax, x, y-0.68, name, 11, '#222', 'bold')
    actor(1.1, 3.4, '学生（我）')
    actor(9.9, 3.9, '学委')
    actor(9.9, 1.7, '授课教师')
    # 连线
    for y in [4.7, 3.5, 2.3]:
        arrow(ax, 1.55, 3.4, 2.9, y, GREY, 1.2, style='-')
    for y in [4.7, 3.5]:
        arrow(ax, 9.4, 3.9, 8.5, y, GREY, 1.1, style='-')
    arrow(ax, 9.4, 3.9, 6.8, 1.25, GREY, 1.1, style='-')
    arrow(ax, 9.4, 1.7, 6.8, 1.25, GREY, 1.1, style='-')
    t(ax, 5.5, 0.25, '说明：学生使用核心功能；学委与教师拥有知识库管理与学情查看权限', 9.5, GREY)
    fig.savefig(f'{OUT}/fig2_usecase.png', dpi=170, bbox_inches='tight'); plt.close(fig)


# ============ 图3-1 方案对比雷达图 ============
def fig_radar():
    labels = ['转写准确率', '结构化程度', '检索效率', '复习辅助', '成本友好', '使用门槛低']
    angles = np.linspace(0, 2*np.pi, len(labels), endpoint=False).tolist()
    angles += angles[:1]
    data = {
        '手工笔记': [55, 40, 30, 45, 95, 80],
        '录音笔+人工': [65, 35, 35, 40, 70, 65],
        '通用AI总结': [80, 70, 55, 50, 60, 75],
        '课代表AI（本方案）': [90, 92, 90, 88, 82, 85],
    }
    colors = [GREY, ORANGE, '#3B82C4', RED]
    fig, ax = plt.subplots(figsize=(7.4, 6.4), subplot_kw=dict(polar=True))
    for (name, vals), c in zip(data.items(), colors):
        v = vals + vals[:1]
        ax.plot(angles, v, color=c, lw=2, label=name)
        ax.fill(angles, v, color=c, alpha=0.10)
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(labels, fontproperties=fp, fontsize=11)
    ax.set_yticks([20, 40, 60, 80, 100]); ax.set_yticklabels(['20','40','60','80','100'], fontsize=8, color='#999')
    ax.set_ylim(0, 100)
    ax.set_title('四种方案多维对比（满分100）', fontproperties=fp, fontsize=14, color=BLUE, pad=18)
    leg = ax.legend(loc='upper right', bbox_to_anchor=(1.32, 1.12), prop=fp, fontsize=9.5)
    fig.tight_layout(); fig.savefig(f'{OUT}/fig3_radar.png', dpi=170, bbox_inches='tight'); plt.close(fig)


# ============ 图4-1 系统架构图 ============
def fig_arch():
    fig, ax = newfig(11, 7.2, (0, 11), (0, 7.2))
    t(ax, 5.5, 6.95, '系统总体架构图', 15, BLUE, 'bold')
    layers = [
        (5.7, '用户层', '微信小程序  |  Web 端  |  学委/教师管理台', LBLUE, BLUE),
        (4.4, '应用服务层', '课堂速记   智能整理   复习计划   知识库问答   学情看板', LGREEN, GREEN),
        (3.1, 'AI 能力层', 'Whisper 语音转写   ·   LLM 摘要/抽重点   ·   Embedding 向量化   ·   RAG 检索', LORANGE, ORANGE),
        (1.8, '数据层', '音频/转写文本   结构化笔记   向量索引   问答日志', LPURPLE, PURPLE),
        (0.6, '基础设施', '对象存储   MySQL   向量数据库   消息队列', LGREY, GREY),
    ]
    for y, name, content, fc, ec in layers:
        rbox(ax, 0.5, y, 10.0, 1.0, fc, ec, rad=0.12, lw=1.8)
        rbox(ax, 0.65, y+0.15, 1.5, 0.7, ec, ec, rad=0.1, lw=1)
        t(ax, 1.4, y+0.5, name, 11.5, 'white', 'bold')
        t(ax, 6.0, y+0.5, content, 10.3, '#222')
    for y in [5.7, 4.4, 3.1, 1.8]:
        arrow(ax, 5.5, y-0.02, 5.5, y-1.18, '#9AA6B4', 1.4)
    fig.savefig(f'{OUT}/fig4_arch.png', dpi=170, bbox_inches='tight'); plt.close(fig)


# ============ 图4-2 主流程图 ============
def fig_flow():
    fig, ax = newfig(11, 6.6, (0, 11), (0, 6.6))
    t(ax, 5.5, 6.3, '课堂速记主流程图', 15, BLUE, 'bold')
    steps = [
        (0.8, 4.8, 1.9, 0.9, '开始上课', LBLUE, BLUE),
        (3.3, 4.8, 1.9, 0.9, '手机录音', LBLUE, BLUE),
        (5.8, 4.8, 1.9, 0.9, '上传音频', LBLUE, BLUE),
        (8.3, 4.8, 1.9, 0.9, '转写文本', LGREEN, GREEN),
    ]
    for x, y, w, h, name, fc, ec in steps:
        rbox(ax, x, y, w, h, fc, ec, rad=0.12, lw=1.6)
        t(ax, x+w/2, y+h/2, name, 11, ec, 'bold')
    for x1, x2 in [(2.7, 3.3), (5.2, 5.8), (7.7, 8.3)]:
        arrow(ax, x1, 5.25, x2, 5.25)
    arrow(ax, 9.25, 4.8, 9.25, 3.6)
    # 判断
    dia = Polygon([[9.25,3.6],[10.3,3.0],[9.25,2.4],[8.2,3.0]], closed=True,
                  fc=LORANGE, ec=ORANGE, lw=1.6, zorder=2)
    ax.add_patch(dia); t(ax, 9.25, 3.0, '质量\n合格?', 9.5, ORANGE, 'bold')
    arrow(ax, 8.2, 3.0, 6.6, 2.0, ORANGE, 1.4)
    t(ax, 7.4, 2.35, '否', 10, ORANGE, 'bold')
    rbox(ax, 4.3, 1.5, 2.3, 1.0, LRED, RED, rad=0.12, lw=1.6)
    t(ax, 5.45, 2.0, '人工校正', 11, RED, 'bold')
    arrow(ax, 5.45, 1.5, 7.15, 0.92, RED, 1.4)
    arrow(ax, 9.25, 2.4, 9.25, 1.5, GREEN, 1.4)
    t(ax, 9.55, 1.95, '是', 10, GREEN, 'bold')
    # 下方主干
    steps2 = [
        (7.2, 0.55, 3.5, 0.75, 'LLM 结构化 → 生成笔记/重点', LPURPLE, PURPLE),
        (3.2, 0.55, 3.6, 0.75, '存入知识库 → 学生复习/提问', LBLUE, BLUE),
        (0.3, 0.55, 2.5, 0.75, 'RAG 检索回答', LGREEN, GREEN),
    ]
    for x, y, w, h, name, fc, ec in steps2:
        rbox(ax, x, y, w, h, fc, ec, rad=0.12, lw=1.6)
        t(ax, x+w/2, y+h/2, name, 9.8, ec, 'bold')
    arrow(ax, 7.2, 0.92, 6.85, 0.92); arrow(ax, 3.2, 0.92, 2.85, 0.92)
    fig.savefig(f'{OUT}/fig4_flow.png', dpi=170, bbox_inches='tight'); plt.close(fig)


# ============ 图4-3 界面原型：录音页 ============
def fig_ui_record():
    fig, ax = newfig(5.2, 8.2, (0, 5.2), (0, 8.2))
    rbox(ax, 0.5, 0.3, 4.2, 7.6, '#F7F9FC', '#33475B', rad=0.25, lw=2)
    rbox(ax, 0.5, 7.2, 4.2, 0.7, BLUE, BLUE, rad=0.25, lw=1)
    t(ax, 2.6, 7.55, '9:41   信号满格  电量 86%', 9, 'white')
    t(ax, 2.6, 6.65, '课堂速记', 15, BLUE, 'bold')
    t(ax, 2.6, 6.15, '数据结构 · 第5讲', 11, GREY)
    rbox(ax, 0.9, 4.4, 3.4, 1.5, 'white', '#CBD5E1', rad=0.15, lw=1.2)
    t(ax, 2.6, 5.5, '00:42:18', 22, '#222', 'bold')
    t(ax, 2.6, 4.85, '正在录音… 电量充足', 10, GREY)
    # 波形
    np.random.seed(3)
    xs = np.linspace(0.95, 4.25, 60)
    ys = np.abs(np.sin(xs*6))*np.random.uniform(0.3,1,60)*0.65 + 4.05
    ax.plot(xs, ys, color=GREEN, lw=1.6, alpha=0.85, zorder=4)
    ax.add_patch(Circle((2.6, 3.2), 0.72, fc=LRED, ec=RED, lw=2, zorder=3))
    ax.add_patch(Circle((2.6, 3.2), 0.45, fc=RED, ec=RED, zorder=4))
    t(ax, 2.6, 2.05, '点击停止', 10, GREY)
    rbox(ax, 0.9, 0.9, 3.4, 0.8, LBLUE, BLUE, rad=0.15, lw=1.4)
    t(ax, 2.6, 1.3, '标记重点  ★', 11, BLUE, 'bold')
    fig.savefig(f'{OUT}/fig4_ui_record.png', dpi=170, bbox_inches='tight'); plt.close(fig)


# ============ 图4-4 界面原型：智能笔记页 ============
def fig_ui_notes():
    fig, ax = newfig(5.2, 8.2, (0, 5.2), (0, 8.2))
    rbox(ax, 0.5, 0.3, 4.2, 7.6, '#F7F9FC', '#33475B', rad=0.25, lw=2)
    rbox(ax, 0.5, 7.2, 4.2, 0.7, BLUE, BLUE, rad=0.25, lw=1)
    t(ax, 2.6, 7.55, '‹  智能笔记        ⋯', 10, 'white')
    t(ax, 2.6, 6.98, '第5讲 · 快速排序', 12.5, BLUE, 'bold')
    blocks = [
        (5.55, 1.25, '【核心知识点】', LBLUE, BLUE,
         '分治思想：选枢纽 → 分区 → 递归。\n平均时间复杂度 O(nlogn)。'),
        (4.05, 1.25, '【课堂例题】', LGREEN, GREEN,
         '对 [6,1,8,2,5] 取首元素为枢纽，\n一次划分后为 [1,2,5,6,8]。'),
        (2.75, 1.05, '【易错点】', LORANGE, ORANGE,
         '最坏情况下退化为 O(n²)，\n枢纽选取很关键。'),
    ]
    for y, h, title, fc, ec, body in blocks:
        rbox(ax, 0.85, y, 3.5, h, fc, ec, rad=0.12, lw=1.3)
        t(ax, 1.0, y+h-0.22, title, 10.5, ec, 'bold', ha='left')
        t(ax, 1.0, y+h-0.55, body, 8.2, '#333', ha='left', va='top')
    rbox(ax, 0.85, 1.45, 3.5, 1.05, 'white', '#CBD5E1', rad=0.12, lw=1.2)
    t(ax, 1.0, 2.2, '已生成 8 张复习卡片', 10, PURPLE, 'bold', ha='left')
    t(ax, 1.0, 1.85, '明日自动推送复习提醒', 8.8, GREY, ha='left')
    rbox(ax, 0.85, 0.65, 3.5, 0.6, GREEN, GREEN, rad=0.12, lw=1)
    t(ax, 2.6, 0.95, '开始复习', 10.5, 'white', 'bold')
    fig.savefig(f'{OUT}/fig4_ui_notes.png', dpi=170, bbox_inches='tight'); plt.close(fig)


# ============ 图4-5 界面原型：知识库问答页 ============
def fig_ui_qa():
    fig, ax = newfig(5.2, 8.2, (0, 5.2), (0, 8.2))
    rbox(ax, 0.5, 0.3, 4.2, 7.6, '#F7F9FC', '#33475B', rad=0.25, lw=2)
    rbox(ax, 0.5, 7.2, 4.2, 0.7, BLUE, BLUE, rad=0.25, lw=1)
    t(ax, 2.6, 7.55, '‹  知识库问答', 10, 'white')
    # 用户气泡
    rbox(ax, 1.7, 5.8, 2.8, 1.0, LBLUE, BLUE, rad=0.15, lw=1.2)
    t(ax, 3.05, 6.3, '快速排序的枢纽\n怎么选比较好？', 9.3, '#222', ha='center')
    # AI 气泡
    rbox(ax, 0.85, 3.55, 3.5, 2.05, 'white', '#CBD5E1', rad=0.15, lw=1.2)
    t(ax, 1.0, 5.35, 'AI 助手', 9.5, BLUE, 'bold', ha='left')
    t(ax, 1.0, 4.95, '推荐三数取中法：取首、中、尾三个', 8.2, '#333', ha='left')
    t(ax, 1.0, 4.62, '元素的中位数作枢纽，可避免有序', 8.2, '#333', ha='left')
    t(ax, 1.0, 4.29, '数组退化为 O(n²)。', 8.2, '#333', ha='left')
    rbox(ax, 1.0, 3.7, 3.1, 0.35, LGREEN, GREEN, rad=0.05, lw=0.8)
    t(ax, 2.55, 3.88, '来源：第5讲 12:30 / 课件P18', 7.4, GREEN)
    # 输入框
    rbox(ax, 0.85, 1.2, 3.5, 0.75, 'white', '#CBD5E1', rad=0.15, lw=1.2)
    t(ax, 1.1, 1.58, '继续追问…', 9, '#999', ha='left')
    ax.add_patch(Circle((3.9, 1.58), 0.26, fc=BLUE, ec=BLUE, zorder=3))
    t(ax, 3.9, 1.58, '↑', 12, 'white', 'bold')
    fig.savefig(f'{OUT}/fig4_ui_qa.png', dpi=170, bbox_inches='tight'); plt.close(fig)


# ============ 图5-1 AI协作时间线 ============
def fig_collab():
    fig, ax = newfig(11, 5.6, (0, 11), (0, 5.6))
    t(ax, 5.5, 5.3, '项目复盘：与 AI 协作的五阶段', 15, BLUE, 'bold')
    ax.plot([0.8, 10.2], [2.9, 2.9], color='#B8C4D2', lw=3, zorder=1)
    phases = [
        (1.4, '需求澄清', '我：描述场景\nAI：归纳痛点'),
        (3.4, '方案设计', '我：定目标\nAI：生成用例/架构'),
        (5.4, '编码实现', '我：审阅把关\nAI：写核心代码'),
        (7.4, '调试优化', '我：测试反馈\nAI：定位修复'),
        (9.4, '文档复盘', '我：反思总结\nAI：润色排版'),
    ]
    for i, (x, name, desc) in enumerate(phases):
        c = [BLUE, GREEN, ORANGE, PURPLE, RED][i]
        ax.add_patch(Circle((x, 2.9), 0.22, fc=c, ec='white', lw=2, zorder=3))
        t(ax, x, 4.35, name, 11, c, 'bold')
        t(ax, x, 3.75, desc, 8.8, '#333')
        rbox(ax, x-0.85, 1.2, 1.7, 1.0, '#F4F7FB', '#CBD5E1', rad=0.1, lw=1)
        t(ax, x, 1.95, f'效率 +{[30,50,70,45,60][i]}%', 9, c, 'bold')
    fig.savefig(f'{OUT}/fig5_collab.png', dpi=170, bbox_inches='tight'); plt.close(fig)


# ============ 图6-1 token经济示意 ============
def fig_token():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.8))
    # 左：一次笔记生成的 token 构成
    sizes = [58, 16, 14, 12]
    labels = ['转写文本\n58%', '指令模板\n16%', '历史上下文\n14%', '生成输出\n12%']
    colors = [BLUE, GREEN, ORANGE, PURPLE]
    ax1.pie(sizes, labels=labels, colors=colors, startangle=90,
            textprops={'fontproperties': fp, 'fontsize': 9.5},
            wedgeprops={'edgecolor': 'white', 'linewidth': 1.5})
    ax1.set_title('一次笔记生成的 token 构成', fontproperties=fp, fontsize=12.5, color=BLUE, pad=10)
    # 右：优化前后消耗对比
    cats = ['原始全文', '精简分块', '增量更新']
    cost = [100, 42, 28]
    bars = ax2.bar(cats, cost, color=[RED, ORANGE, GREEN], width=0.55, zorder=3)
    for b, v in zip(bars, cost):
        ax2.text(b.get_x()+b.get_width()/2, v+2, f'{v}', ha='center', fontproperties=fp, fontsize=11)
    ax2.set_ylim(0, 115); ax2.grid(axis='y', alpha=0.25, zorder=0)
    ax2.set_ylabel('相对 token 消耗', fontproperties=fp, fontsize=10)
    ax2.set_title('不同策略的 token 消耗（原始=100）', fontproperties=fp, fontsize=12.5, color=BLUE, pad=10)
    for lab in ax2.get_xticklabels(): lab.set_fontproperties(fp); lab.set_fontsize(10.5)
    for lab in ax2.get_yticklabels(): lab.set_fontproperties(fp)
    ax2.spines[['top','right']].set_visible(False)
    fig.tight_layout(); fig.savefig(f'{OUT}/fig6_token.png', dpi=170, bbox_inches='tight'); plt.close(fig)


if __name__ == '__main__':
    fig_scene(); fig_demand(); fig_usecase(); fig_radar()
    fig_arch(); fig_flow(); fig_ui_record(); fig_ui_notes(); fig_ui_qa()
    fig_collab(); fig_token()
    print('ALL DONE')
    print('\n'.join(sorted(os.listdir(OUT))))
