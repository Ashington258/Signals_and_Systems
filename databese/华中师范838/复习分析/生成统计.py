"""人工逐题编码，自动汇总。标准库即可运行；不修改真题和参考解析。"""
from pathlib import Path
from collections import Counter
import json
import math
from fractions import Fraction

SCORE_YEARS = range(2023, 2027)
SCORE_NOTE = ('2023—2026按老师约数作训练估分。每年选择与填空按编号同价平分70分，计算大题按编号同价平分80分。'
              '按未舍入的权重汇总，单题显示两位小数或分数。2022的11道混合题及更早各卷逐题分值留空。'
              '卷面印刷标注另见[2026题面说明](../md/2026.md)。')
REPORT = '[近五年高频考点分值覆盖](近五年高频考点分值覆盖.md)'

ROOT = Path(__file__).resolve().parent
SRC = ROOT.parent / 'md'
TOPICS = {
    'A': '信号基础、冲激与波形变换',
    'B': '系统性质判断',
    'C': '连续卷积与时域LTI关系',
    'D': '连续傅里叶变换与傅里叶级数',
    'E': '连续频响、滤波与无失真',
    'F': '采样、带宽与调制',
    'G': '拉普拉斯、ROC、零极点与系统函数',
    'H': '初始条件、微分方程响应与响应分解',
    'I': '离散序列、周期与卷积',
    'J': '离散时间傅里叶变换DTFT',
    'K': 'Z变换、差分方程与离散系统函数',
}
# 年份由 @ 指定。题号|题型|源行号|主考点+次考点|概括|材料问题。
# 一道编号题仅记一条；多个空/多个小问不展开；主考点互斥，次考点可交叉。
DATA = r'''
@2012
一-1|填空|24|B|乘阶跃系统的线性、时不变、因果性|时不变提问OCR缺字
一-2|填空|26|FD|采样间隔与时间尺度变化|参考解析存在二倍因子问题
一-3|填空|28|D|周期冲激串的傅里叶级数和变换|
一-4|填空|30|DA|阶跃信号的傅里叶变换|
一-5|填空|32|G|由H(s)求冲激响应|题干未显式给ROC
一-6|填空|34|D|傅里叶微分性质和逆变换求积分|
二|计算|36|C|由输入输出积分关系识别h(t)|参考答案推导有错漏
三|画图|38|DA|偶对称和奇次谐波补全周期波形|
四|计算|45|HG|微分方程、初始条件与全响应|初始导数OCR丢失
五|计算|47|EB|由h(t)判断稳定性、直流响应与相位失真|依赖插图
六|计算|56|GB|H(s)、零极点、稳定/因果约束下逆变换|
七|画图|72|FED|系统框图中的频谱搬移与滤波|依赖插图
@2013
一-1|填空|24|B|微分器的系统性质判断|
一-2|填空|26|HA|微分方程的0-到0+初始跳变|方程与导数OCR严重缺失
一-3|填空|30|D|sinc类信号的傅里叶变换|题干缺设问；由解析确认考点
一-4|填空|32|GF|单边冲激串与采样信号的拉普拉斯变换|采样信号参考答案需另核
一-5|填空|36|GB|虚轴极点的因果系统稳定性|
一-6|填空|38|G|带状ROC对应双边拉普拉斯逆变换|
一-7|填空|40|FD|余弦调制的频谱搬移|
一-8|填空|42|FD|信号平方后的奈奎斯特采样率|
一-9|填空|44|G|左右边指数信号相加的ROC|
一-10|填空|46|GA|冲激缩放与阶跃的拉普拉斯变换|
二-1|画图|50|A|反演、缩放和平移的逆向波形变换|依赖插图
二-2|画图|54|C|利用线性和时不变性组合输出波形|依赖插图
三|计算|64|G|由X(s)、Y(s)反求H(s)、h(t)|按零状态关系处理需核条件
四|计算|66|EDC|理想低通滤波与无失真条件|
五|计算|67|G|系统框图转系统函数与微分方程|依赖插图
六|计算|71|FDE|Hilbert支路及调制系统的频谱作图|依赖插图
@2014
一-1|填空|24|B|含反转输入的系统性质判断|第二项OCR为alpha，参考解析按x处理
一-2|填空|26|CA|串并联系统总冲激响应|依赖插图
一-3|填空|33|D|双冲激的傅里叶变换|
一-4|填空|35|D|复指数的傅里叶变换|
一-5|填空|37|FD|微分对采样带宽的影响|
一-6|填空|39|GA|冲激与阶跃之和的拉普拉斯变换|题号6在OCR中缺失
一-7|填空|41|G|框图转微分方程|依赖插图
二-1|画图|48|C|已知一组输入输出求组合输出|依赖插图
二-2|画图|64|D|两sinc乘积的频谱卷积作图|
三|计算|66|GE|由频响写微分方程并求h(t)|
四|计算|72|FDE|平方调制、带通滤波和频谱图|依赖插图
五|计算|81|GB|零极点、直流增益、ROC、h(t)与输出|依赖插图
@2015
一-1|填空|24|B|时间反转/变换系统的四性质|输入自变量OCR不清
一-2|填空|26|HG|全响应、零输入和零状态响应|微分方程OCR严重缺失
一-3|填空|30|FD|尺度变化后不混叠采样周期|参考解析采样不等号需纠正
一-4|填空|32|ED|sinc乘积形成的滤波器对谐波的响应|
一-5|填空|34|G|由输入输出反求系统函数、微分方程和h(t)|
一-6|填空|36|FD|微分后信号的奈奎斯特率|
一-7|填空|38|G|右边信号的拉普拉斯ROC|
二-1|画图|42|A|波形与冲激相乘的抽样作图|依赖插图
二-2|画图|47|C|输入分解为平移叠加求输出|依赖插图
三|计算|60|CA|信号与多个移位冲激的卷积|OCR乘号与卷积号需核
四|计算|62|E|全通系统对余弦的特征函数响应|
五|计算|64|GB|依据因果稳定、积分性和初值条件构造H(s)|高综合度
六|计算|76|G|回波冲激串、几何级数、系统函数与ROC|回波个数描述OCR缺失
@2017
一-1|填空|22|B|含反转输入的无记忆、线性、因果、稳定判断|
一-2|填空|24|CA|阶跃响应求h(t)，再用叠加求新响应|
一-3|填空|26|H|微分方程初始跳变|方程与导数OCR缺失
一-4|填空|28|EDC|含时移sinc信号通过理想低通|
一-5|填空|30|EG|由H(s)识别低通滤波特性|
一-6|填空|32|FD|平方信号的采样率|
一-7|填空|34|EDB|由频谱对称性判断h(t)实偶性与因果性|依赖插图
二-1|画图|43|FDE|调制滤波系统的频谱图|框图可能在OCR中缺图
二-2|画图|49|DA|偶对称、半波反对称补全波形|
二-3|计算|54|GE|由输入输出求频响、h(t)和微分方程|原材料未单列计算题标题
二-4|计算|54|G|零极点与信号支撑条件限定ROC|题4与题3在同一OCR行；依赖插图
二-5|计算|60|GB|因果、极点、常量响应和初值构造H(s)|题设常量输入与ROC兼容性需核
@2020
一-1|填空|22|CA|冲激卷积的时移|
一-2|填空|24|B|含时间系数与x(0)的系统性质|题干OCR缺失
一-3|填空|26|DC|两sinc卷积对应频谱相乘|题干缺设问；由解析确认考点
一-4|填空|28|FD|时间扩展后的采样周期|题干与解析出现t/2和t/4不一致
一-5|填空|30|CA|阶跃响应求h(t)后与输入卷积|
一-6|填空|32|FD|sinc余弦调制的频谱|
一-7|填空|34|D|频谱实部与时域偶部关系|题干指数符号和设问条件需核
一-8|填空|36|D|周期信号实部、偶部对应级数系数|
一-9|填空|38|EG|全通型有理函数的幅度谱|
一-10|填空|40|D|反对称双冲激的傅里叶变换|
一-11|填空|42|E|无失真传输的幅频、相频条件|
二-1|画图|46|GE|从h(t)画零极点和幅频曲线|
二-2|画图|48|D|两sinc乘积的频谱卷积图|
三|计算|50|ED|线性相位理想低通对正弦的响应|
四|计算|52|G|利用H(s)正求输出和反求输入|
五|计算|58|GB|微分方程求H(s)，稳定条件下双边h(t)|方程导数OCR不清
六|计算|60|GEB|微分方程、ROC、零极点、因果性与指数特征响应|缺少因果/ROC约束时不能唯一指定ROC
@2021
一-1|填空|20|A|冲激抽样与变上限积分|积分上限OCR不清
一-2|填空|22|CA|冲激卷积与时移|
一-3|填空|24|B|正弦系数乘输入的四性质|
一-4|填空|26|C|图形卷积在单点的值|依赖插图
一-5|填空|34|BC|双边衰减指数h(t)的因果与稳定判断|
一-6|填空|36|D|傅里叶尺度、频移、微分性质组合|
一-7|填空|42|GA|多项式拉普拉斯逆变换与冲激导数|
二-1|画图|46|CA|冲激导数卷积、平移及波形求导|冲激导数记号的求导变量需核
二-2|画图|52|FD|抽样后频谱周期复制|依赖插图
三-1|计算|60|D|sinc平方积分与能量关系|
三-2|计算|62|FD|三角脉冲调制的傅里叶变换|
三-3|计算|64|G|零极点及初值确定h(t)|依赖插图；初值条件需核
三-4|计算|68|FD|框图运算后的频带与最大采样周期|依赖插图
三-5|计算|76|G|共轭极点、加权积分性、初值构造X(s)和ROC|加权函数和初值OCR可疑
@2022
1|混合简答/计算|20|AC|冲激卷积、阶跃积分与冲激导数乘积|
2|混合简答/计算|22|B|余弦相乘和绝对值系统的性质|
3|混合简答/计算|24|FD|乘积带宽、尺度变化与采样周期|
4|混合简答/计算|26|J|右边指数序列的DTFT|
5|混合简答/计算|28|G|由H(s)正求输出和反求输入|
6|混合简答/计算|30|HGB|微分方程求H(s)、h(t)、零输入、全响应及稳定性|
7|混合简答/计算|42|KJ|H(z)、差分方程、频响和阶跃响应|缺ROC；解析补稳定条件，不能视为原题已给
8|混合简答/计算|50|EG|最小相位、全通与无失真的区分|
9|混合简答/计算|56|D|符号函数傅里叶正、逆变换|
10|混合简答/计算|62|I|两个有限冲激序列与阶跃序列的卷积|题号10被OCR打散
11|混合简答/计算|72|IH|初态不变时由两组全响应推出新全响应|
@2023
一-1|选择|20|B|x(4t)系统线性、时变和因果判断|
一-2|选择|22|C|积分器的冲激响应|
一-3|选择|24|A|三角函数与冲激相乘|
一-4|选择|26|C|卷积的时移相加规律|
一-5|选择|28|D|傅里叶反转和时移的组合|
一-6|选择|30|D|连续非周期信号的频谱形态|
一-7|选择|32|H|由零状态波形区分激励类型|缺必要系统描述的可能性；依赖插图
一-8|选择|38|D|实奇信号的频谱对称性|
一-9|选择|40|I|抽取和插零后的序列周期性|题号9混在公式行中
一-10|选择|42|GB|频响存在、ROC与稳定关系|题目说法需限定普通/广义变换及系统类别
一-11|选择|44|GA|微分与延时系统的H(s)|题干含延时而选项疑似均缺延时因子
一-12|选择|47|BI|自变量取绝对值的离散系统性质|
一-13|选择|49|J|DTFT的2π周期性|
一-14|选择|51|J|实偶序列的频谱对称性|
一-15|选择|53|K|Z变换ROC与左边序列|
二-1|填空|57|A|冲激及冲激导数的筛选积分|
二-2|填空|59|D|复指数的傅里叶变换|
二-3|填空|61|FD|余弦调制后的奈奎斯特采样率|
二-4|填空|63|ED|理想高通频响反变换求h(t)|分段条件OCR损坏
二-5|填空|65|D|频域冲激的傅里叶逆变换|
二-6|填空|67|CG|由阶跃响应反求系统再求新输入响应|
二-7|填空|69|E|有限谐波输入的特征函数响应|
二-8|填空|71|G|t乘指数的拉普拉斯变换|
二-9|填空|73|G|单边拉普拉斯逆变换与时移|
二-10|填空|75|GH|阶跃响应终值和终值定理|
二-11|填空|77|EG|全通型函数的幅度谱|
二-12|填空|79|I|有限长离散线性卷积|原点箭头需看图
二-13|填空|81|I|离散余弦序列周期|
二-14|填空|83|K|因果系统的Z逆变换求h(n)|
二-15|填空|85|KB|因果稳定离散系统的极点条件|
三-1|计算|89|CA|串并联系统总冲激响应|题干框图在OCR中缺图，解析中有图
三-2|计算|91|FDE|调制后经过带通滤波求输出|依赖插图
三-3|计算|95|HG|二阶系统零输入、零状态和全响应|
三-4|计算|103|E|由幅相频响求直流加余弦的输出|依赖插图
三-5|计算|107|GB|零极点和高频增益构造H(s)，枚举ROC|
三-6|计算|114|G|由输入输出与框图反求系统函数和ROC|依赖插图
三-7|计算|122|J|含负序号起点的na^n序列DTFT|
三-8|计算|124|K|稳定差分系统的零极点|
三-9|计算|132|KIB|H(z)转差分方程；稳定与因果两情形求输出|
@2024
一-1|选择|22|B|含反转输入的线性和时不变性|
一-2|选择|24|A|冲激缩放、筛选、积分和偶性|OCR积分上限错误
一-3|选择|26|H|零输入响应与自由响应的关系|
一-4|选择|28|D|周期矩形脉冲的谱线间隔|
一-5|选择|30|D|实偶信号与频谱的对称性|高斯信号被称作矩形，原资料也有题面问题
一-6|选择|32|FD|sinc调制后的频带宽度|
一-7|选择|34|EG|频响因子分解和系统级联|阶次/选项OCR需核
一-8|选择|36|EG|根据Y/H反求输入|
一-9|选择|39|E|幅频、相频条件与无失真输入选择|依赖插图
一-10|选择|49|EB|理想滤波器的因果性与可实现性|
一-11|选择|51|G|积分、指数加权后变换的零极点|微分阶次OCR可疑
一-12|选择|57|BI|x(n²)的系统性质|
一-13|选择|59|K|Z变换时移性质|
一-14|选择|61|KB|因果稳定H(z)的极点位置|
一-15|选择|63|K|有限左边序列的Z变换ROC端点|
二-1|填空|67|A|指数与冲激相乘后求导|
二-2|填空|69|H|给全响应反求起始状态与常系数|
二-3|填空|71|CA|含反转平移的图形卷积单点值|依赖插图
二-4|填空|77|CA|延时器、积分器和微分器的h(t)|
二-5|填空|79|FD|sinc平方的采样间隔|
二-6|填空|81|EG|由微分方程判断低通特性|方程导数OCR错误
二-7|填空|83|GB|共轭极点的因果系统稳定性|
二-8|填空|85|I|离散正弦序列基本周期|分母OCR为T，需核原式
二-9|填空|87|I|有限序列线性卷积|序列原点需核
二-10|填空|89|IB|离散LTI因果性的h(n)条件|
三-1|计算|93|HCG|两组全响应求零输入及新输入全响应|需初始状态一致；指数OCR错误
三-2|计算|99|ECG|有限长指数冲激响应的阶跃响应|
三-3|计算|101|FDE|滤波、余弦调制、再滤波的输出|依赖插图
三-4|计算|113|FDE|延时低通h(t)与调制解调输出|依赖插图
三-5|计算|125|G|零极点、积分确定增益，求h(t)与微分方程|依赖插图
三-6|计算|133|I|有限指数序列与双冲激卷积|
三-7|计算|135|KJ|差分系统的频响和两种输入的输出|
三-8|计算|147|KIB|由离散阶跃响应求H(z)、h(n)、因果与稳定|
@2025
一-1|选择|21|A|能量信号与功率信号的辨析|δ的平方不能直接按普通函数能量积分理解
一-2|选择|66|B|积分器的线性和时不变性|
一-3|选择|122|H|暂态、稳态、自由与强迫响应辨析|原题部分指数印刷不一致
一-4|选择|138|C|卷积的尺度变换及幅度因子|
一-5|选择|192|D|正弦信号最高频率的Hz换算|
一-6|选择|212|D|频谱连续周期性、有限时长与谐波辨析|部分选项表述需限定非零信号
一-7|选择|230|D|实信号偶部对应频谱实部|
一-8|选择|246|ED|矩形频响与sinc输入的滤波输出|
一-9|选择|272|G|含延迟因子的拉普拉斯逆变换|参考解析ROC未取最大域
一-10|选择|300|G|终值定理适用条件与振荡终值|
一-11|选择|316|IB|累加器的因果性与BIBO稳定性|
一-12|选择|334|G|实系数系统的零点共轭性|
一-13|选择|345|K|实序列Z变换的共轭性质|
一-14|选择|369|K|指数加权对应Z平面尺度变换|
二-1|填空|385|A|冲激缩放和变上限积分|
二-2|填空|407|BG|右边衰减指数h(t)的稳定性|
二-3|填空|417|D|sinc积分与零频值|
二-4|填空|441|DCF|sinc卷积后频带宽度|解析忽略幅度常数但不影响带宽结论
二-5|填空|461|E|负频率复指数的特征函数响应|
二-6|填空|482|C|由卷积型积分识别h(t)|核函数OCR为-t-τ；原PDF为-(t-τ)
二-7|填空|495|ED|理想低通对多谐波输入的响应|
二-8|填空|517|FD|调制后最高频率与奈奎斯特间隔|
二-9|填空|533|G|延迟后的单边拉普拉斯逆变换|
二-10|填空|559|GB|二阶系统临界稳定参数及延迟h(t)|临界稳定不等于BIBO稳定
二-11|填空|587|K|给ROC的Z逆变换|
二-12|填空|605|J|离散周期余弦的DTFT冲激谱|
三-1|计算|619|HG|二阶微分方程的h(t)、零输入、零状态及全响应|参考解析全响应公式有OCR错漏
三-2|计算|686|ED|线性相位理想高通反变换求h(t)|解析中间时移因子正负不一致
三-3|计算|734|DA|频域微分关系与Parseval求未知常数|
三-4|计算|778|G|枚举全部ROC并写双边拉普拉斯逆变换|
三-5|计算|817|GEB|指数特征函数求参数、约零极点和稳定性|
三-6|计算|875|GED|全通系统H(s)、零极点、幅相频响与稳定性|相位分段端点与分支需自行校验
三-7|计算|937|KJB|FIR差分方程、h(n)、DTFT及(-1)^n调制|中间Z表达式指数OCR错误
三-8|计算|985|KJ|递归系统H(z)、h(n)、频响与余弦输出|参考解析将相位表达不完整等同方法错误，需辨析
三-9|计算|1079|KIB|稳定条件求h(n)，卷积与Z变换两法求阶跃响应|参考解析一处把H的ROC写成Y的ROC；另有符号错漏
'''

def load_new_paper(year):
    path = ROOT / f'{year}逐题.json'
    records = json.loads(path.read_text(encoding='utf-8-sig'))
    source_lines = (SRC / f'{year}.md').read_text(encoding='utf-8-sig').splitlines()
    if not isinstance(records, list) or not records:
        raise ValueError(f'{path.name} 须为非空题目数组')
    rows = []
    previous = 0
    for r in records:
        q = r['question']
        line = r['line']
        tags = r['tags']
        score = r['score']
        if not all(isinstance(s, str) and s.strip() for s in (q, r['kind'], r['summary'])):
            raise ValueError(f'{year} {q} 的题号、题型或摘要缺失')
        if type(line) is not int or not previous < line <= len(source_lines) or not source_lines[line-1].strip():
            raise ValueError(f'{year} {q} 题干起始行错误：{line}')
        if not isinstance(tags, list) or r['primary'] not in tags or set(tags) - TOPICS.keys() or len(tags) != len(set(tags)):
            raise ValueError(f'{year} {q} 考点标记错误：{tags}')
        if score is not None and (type(score) not in (int, float) or not math.isfinite(score) or score < 0):
            raise ValueError(f'{year} {q} 参考分错误：{score}')
        answer = r.get('answer_line')
        if answer is not None and (type(answer) is not int or not 1 <= answer <= len(source_lines)):
            raise ValueError(f'{year} {q} 解析行错误：{answer}')
        rows.append(dict(r, year=year, source=f'../md/{year}.md', source_excerpt=source_lines[line-1]))
        previous = line
    return rows


def table_cell(value):
    return str(value).replace('|', r'\|').replace('\n', ' ')


def count_row(label, group, kinds):
    counts = Counter(r['kind'] for r in group)
    return '| ' + ' | '.join(map(str, [label, *(counts[k] for k in kinds), len(group)])) + ' |'


def build():
    rows = []
    year = None
    for line in DATA.strip().splitlines():
        if line.startswith('@'):
            year = int(line[1:])
            continue
        q, kind, lineno, tags, summary, note = line.split('|')
        source = SRC / f'{year}.md'
        lineno = int(lineno)
        source_lines = source.read_text(encoding='utf-8').splitlines()
        assert 0 < lineno <= len(source_lines)
        assert set(tags) <= TOPICS.keys()
        rows.append(dict(year=year, question=q, kind=kind, line=lineno,
                         primary=tags[0], tags=list(tags), summary=summary,
                         source=f'../md/{year}.md', source_excerpt=source_lines[lineno-1],
                         score=None, note=note))
    rows.extend(load_new_paper(2026))
    if len({(r['year'], r['question']) for r in rows}) != len(rows):
        raise ValueError('同一年度有重复题号')
    year_counts = Counter(r['year'] for r in rows)
    years = sorted(year_counts)
    weights = {}
    for year in SCORE_YEARS:
        paper = [r for r in rows if r['year'] == year]
        counts = Counter(r['kind'] for r in paper)
        if counts.keys() != {'选择', '填空', '计算'}:
            raise ValueError(f'{year}题型不完整或含未定义的配分组：{counts}')
        small = Fraction(70, counts['选择'] + counts['填空'])
        large = Fraction(80, counts['计算'])
        weights[year] = (counts, small, large)
        for r in paper:
            score = float(large if r['kind'] == '计算' else small)
            if year == 2026 and r['score'] != score:
                raise ValueError(f"{year}逐题.json {r['question']} 训练估分应为 {score}")
            r['score'] = score
    (ROOT/'逐题编码.json').write_text(json.dumps({'topics':TOPICS,'questions':rows},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    lines = ['# 逐题考点索引', '', '每个独立题号计1题，每题一个主考点，可以有多个附带考点。' + SCORE_NOTE, '', REPORT, '',
             f'共{len(years)}份卷、{len(rows)}题。2025两份补充材料与原卷共用同一组题号。2017二-3至二-5按任务归为计算题，2022保留混合题。', '',
             '源文件定位以题号和行号为准；标准Markdown阅读器未必支持行号跳转。统计脚本不读取参考解析中的重复题干作为新题。','']
    for year in years:
        lines += [f'## {year} 年', '']
        if year == 2025:
            lines += ['[补充题面](../md/2025补充题面.md) · [补充参考答案](../md/2025补充参考答案.md)', '']
        lines += ['| 题号 / 类型 / 源行 | 主考点 | 附带考点 | 具体任务 | 材料问题 |' + (' 训练估分 |' if year in weights else ''),
                  '|---|---|---|---|---|' + ('---:|' if year in weights else '')]
        for r in rows:
            if r['year'] != year: continue
            link=f"[{r['question']} · {r['kind']} · L{r['line']}](../md/{year}.md#L{r['line']})"
            other='；'.join(TOPICS[t] for t in r['tags'] if t != r['primary']) or '—'
            cells = [link, TOPICS[r['primary']], other, r['summary'], r['note'] or '—']
            if year in weights:
                cells.append(f"{r['score']:.2f}")
            lines.append('| ' + ' | '.join(table_cell(v) for v in cells) + ' |')
        lines += ['']
    (ROOT/'逐题考点索引.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    recent_years = years[-3:]
    recent = [r for r in rows if r['year'] in recent_years]
    kinds = list(dict.fromkeys(['选择', '填空', '画图', '计算', '混合简答/计算'] + [r['kind'] for r in rows]))
    lines = ['# 题型与考点统计表', '',
             f'按[逐题编码](逐题编码.json)的年份、题号去重，共{len(years)}份卷、{len(rows)}题。近三份卷为' + '、'.join(map(str,recent_years)) + f'年，共{len(recent)}题。2025补充资料与原卷合并检索，每题只计一次。', '',
             REPORT + ' · [逐题训练估分](逐题考点索引.md) · [截至2025卷的历史分析](考频分析与复习重点.md)', '',
             '## 各年题型数量', '', '| 年份 | ' + ' | '.join(kinds) + ' | 合计 |', '|---|'+'---:|'*(len(kinds)+1)]
    for year in years:
        lines.append(count_row(year, [r for r in rows if r['year']==year], kinds))
    lines += [count_row('合计', rows, kinds), '', '## 主考点题数与考点触及频率', '',
              '每题只计一个主考点。触及涵盖主、次考点，同一年至少有一题触及就计为一年覆盖。百分比按题数计算。', '',
              f'| 考点 | 全样本主考点题数/{len(rows)} | 全样本触及题数 | 年覆盖/{len(years)} | 近三份主考点题数/{len(recent)} | 近三份触及题数 | 近三份年覆盖/{len(recent_years)} |', '|---|---:|---:|---:|---:|---:|---:|']
    for t,name in TOPICS.items():
        prim=sum(r['primary']==t for r in rows)
        touched=[r for r in rows if t in r['tags']]
        rp=sum(r['primary']==t for r in recent)
        rt=[r for r in recent if t in r['tags']]
        lines += [f'| {t} {name} | {prim} ({prim/len(rows):.1%}) | {len(touched)} | {len({r["year"] for r in touched})}/{len(years)} | {rp} ({rp/len(recent):.1%}) | {len(rt)} | {len({r["year"] for r in rt})}/{len(recent_years)} |']
    recent_kinds = [k for k in kinds if any(r['kind']==k for r in recent)]
    lines += ['', '## 近三份卷题型×主考点题数', '', '每题只按主考点归类，横纵可相加。', '',
              '| 主考点 | ' + ' | '.join(recent_kinds) + ' | 合计 |', '|---|' + '---:|'*(len(recent_kinds)+1)]
    for t, name in TOPICS.items():
        lines.append(count_row(f'{t} {name}', [r for r in recent if r['primary']==t], recent_kinds))
    lines.append(count_row('合计', recent, recent_kinds))
    lines += ['','## 年份×考点触及题数','','单题可触及多个考点，横向相加通常大于该年总题数。','','| 年份 | '+' | '.join(TOPICS)+' |','|---|'+'---:|'*len(TOPICS)]
    for year in years:
        lines += [f'| {year} | '+' | '.join(str(sum(r['year']==year and t in r['tags'] for r in rows)) for t in TOPICS)+' |']
    discrete=lambda r: bool(set(r['tags']) & set('IJK'))
    lines += ['','## 离散系统的独立汇总','','同题不因同时标I/J/K而重复。','','| 年份 | 涉及离散系统题数 / 全卷题数 | 计算题中离散题数 / 计算题数 |','|---|---:|---:|']
    for year in (y for y in years if y >= 2022):
        yr=[r for r in rows if r['year']==year]
        calc=[r for r in yr if r['kind']=='计算']
        lines += [f'| {year} | {sum(map(discrete,yr))}/{len(yr)} | '+(f'{sum(map(discrete,calc))}/{len(calc)}' if calc else '混合题不强拆')+' |']
    lines += ['', '## 各年训练配分', '', SCORE_NOTE, '',
              '| 年份 | 选择＋填空题数 | 小题单题 | 小题合计 | 计算题数 | 计算单题 | 计算合计 | 全卷 |',
              '|---|---:|---:|---:|---:|---:|---:|---:|']
    for year, (counts, small, large) in weights.items():
        n, m = counts['选择'] + counts['填空'], counts['计算']
        lines.append(f'| {year} | {n} | {small} | {n * small} | {m} | {large} | {m * large} | {n * small + m * large} |')
    (ROOT/'题型与考点统计表.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print(json.dumps({'questions':len(rows),'recent_questions':len(recent),'year_counts':year_counts,'primary_counts':Counter(r['primary'] for r in rows),'recent_primary_counts':Counter(r['primary'] for r in recent),'recent_discrete':sum(map(discrete,recent))},ensure_ascii=False,indent=2))

if __name__ == '__main__':
    build()
