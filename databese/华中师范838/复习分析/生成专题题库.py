"""从逐题编码构建专题题库。仅标准库；原真题保持不变。

追加2026卷：先运行生成统计.py，再运行 python 生成专题题库.py --append-year 2026。
首次运行：python 生成专题题库.py（题库原址生成，旧日程单独写入 历史/D系列/30天题库）
重新生成：python 生成专题题库.py --force（会覆盖题库中的手写作答/勾选，请先备份）
"""
from pathlib import Path
from collections import defaultdict, Counter
import argparse
import json
import os
import re

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
OUT = BASE / '专题题库'
ROOT = BASE.parent.parent
ARCHIVE = ROOT / '历史' / 'D系列' / '30天题库'
ARCHIVED_NAMES = {'00_总任务板.md', '错题复测板.md', *(f'D{i}.md' for i in range(1, 31))}


def output_path(name):
    return (ARCHIVE if name in ARCHIVED_NAMES else OUT) / name


def relative(target, folder):
    return Path(os.path.relpath(target, folder)).as_posix()


DAYS_FROM_BANK = relative(ARCHIVE, OUT)
BANK_FROM_DAYS = relative(OUT, ARCHIVE)


def study_links(folder):
    study = ROOT / '五板块学习'
    return ' · '.join(f'[{title}]({relative(study / (title + ".md"), folder)})'
                      for title in ('学习计划', '执行约束'))


DB = json.loads((HERE/'逐题编码.json').read_text(encoding='utf-8'))
ROWS = DB['questions']
TOPICS = DB['topics']
CN = {'一':'1','二':'2','三':'3','四':'4','五':'5','六':'6','七':'7'}

def key(year, q):
    return str(year)+'-'+ '-'.join(CN.get(s,s) for s in q.split('-'))

BY_ID = {key(r['year'],r['question']):r for r in ROWS}
FILES = {}

def emit(path, text):
    FILES[str(path)] = text.rstrip()+'\n'

def source_link(r, folder=OUT, answer=False):
    prefix=relative(BASE, folder) + '/'
    n=ANSWER_LINES.get(r['year'],{}).get(r['question']) if answer else r['line']
    fragment=f'#L{n}' if n else ''
    return f"{prefix}md/{r['year']}.md{fragment}"

# 定位原解析，不把不相干的下一题解析冒充本题答案。
# 部分老卷的多道图题共享同一解析块，故共用入口，卡片上明确题号。
ANSWER_LINES = {}
def answer_map(year, qs, lines):
    assert len(qs)==len(lines)
    ANSWER_LINES.setdefault(year,{}).update(zip(qs,lines))

for year, nums in {
    2012:[86,100,110,124,132,140],
    2013:[82,106,120,128,140,152,162,170,174,178],
    2014:[98,124,136,142,154,160,168],
    2015:[85,111,145,157,181,195,201],
    2017:[74,104,120,136,150,154,158],
    2020:[72,76,96,104,120,132,140,142,154,166,174],
    2021:[82,90,98,126,146,156,178],
}.items(): answer_map(year,[f'一-{n}' for n in range(1,len(nums)+1)],nums)
answer_map(2012,['二','三','四','五','六','七'],[152,162,206,224,248,265])
answer_map(2013,['二-1','二-2','三','四','五','六'],[182,182,202,218,234,248])
answer_map(2014,['二-1','二-2','三','四','五'],[182,182,202,216,233])
answer_map(2015,['二-1','二-2','三','四','五','六'],[205,205,217,231,239,258])
answer_map(2017,[f'二-{i}' for i in range(1,6)],[168,190,190,190,190])
answer_map(2020,['二-1','二-2','三','四','六'],[180,198,206,207,244])
answer_map(2021,['二-1','二-2']+[f'三-{i}' for i in range(1,6)],[188,196,204,206,214,224,240])
answer_map(2022,[str(i) for i in range(1,12)],[82,92,138,168,176,254,330,370,387,409,419])
answer_map(2023,[f'一-{i}' for i in range(1,16)],[146,188,208,221,260,268,278,288,297,312,322,345,358,368,378])
answer_map(2023,[f'二-{i}' for i in range(1,16)],[390,406,422,438,452,462,486,496,518,554,580,616,632,642,662])
answer_map(2023,[f'三-{i}' for i in range(1,10)],[670,694,720,766,778,806,838,864,882])
answer_map(2024,[f'一-{i}' for i in range(1,16)],[163,184,192,198,204,210,222,236,260,288,294,330,338,356,364])
answer_map(2024,[f'二-{i}' for i in range(1,11)],[372,388,422,440,450,472,502,508,522,538])
answer_map(2024,[f'三-{i}' for i in range(1,9)],[546,588,610,654,698,748,756,816])
# 2025在提取题干时定位每题后第一个答案/解析标记。

PENDING = {
    '2013-1-2':'微分方程及导数阶次缺失；请核原PDF后再按原题练。D14先做补充题B02。',
    '2013-1-4':'采样信号的定义与原解析表达需重新核对，不纳入基础验收。',
    '2013-3':'题干未明确零状态/初始静止条件；如按H=Y/X解题需先补充条件，先用D13其他题。',
    '2014-1-1':'第二个输入项的字符识别不清；先用2017一-1或2024一-1练同模板。',
    '2015-1-1':'自变量与第二项OCR不清；不要据当前文本判线性。',
    '2015-1-2':'微分方程左侧OCR缺失；先练2022第6题或补充题B05。',
    '2015-6':'回波串参数/个数表述缺漏，作为拓展待核。',
    '2017-1-3':'微分方程导数阶次识别不清，先用B02练初始跳变。',
    '2017-2-1':'原题系统框图可能缺失；现有频谱图片不足以唯一还原系统。',
    '2017-2-4':'零极点及ROC条件表格OCR混乱，原PDF核清后再练。',
    '2017-2-5':'因果条件与常量输入特征响应的ROC兼容性有疑问，只练约束列式。',
    '2020-1-2':'输入关系式OCR缺失，先用D1其他性质题。',
    '2020-1-7':'原解析也注明题目有误，不能由所给频谱实部唯一恢复一般信号。',
    '2020-5':'方程导数需核，且现有答案区缺少与本题对应的解答；其“五、解”实际对应题六。',
    '2020-6':'方程导数需核；未给因果/ROC条件时不能直接断定因果。',
    '2021-2-1':'δ\'(2-t)的求导变量需核，勿把复合函数导数与分布导数混用。',
    '2021-3-3':'题干只写h(0)=1，原解析使用sH(s)初值；须核是否为h(0+)或其他初值。',
    '2021-3-5':'加权信号与初值条件在OCR中缺失/可疑，暂不用于成绩验收。',
    '2023-1-7':'由输出形状判断输入所需系统信息可能缺失，作为辨析题，不计诊断得失。',
    '2023-1-10':'频响存在与BIBO稳定的等价需限定系统及变换意义，不按无条件定理背诵。',
    '2023-2-4':'理想高通的分段频率范围在OCR中损坏；截止频率核清前不能作为唯一答案题。',
    '2024-1-9':'原解析指出单选/多选结论有差别，保留为无失真条件分析题。',
    '2024-1-11':'微分阶次OCR可疑，核原式后再确定零极点数。',
    '2025-1-3':'原题选项中指数印刷不一致，可能影响单选唯一性；先只做暂态/稳态/自由/强迫概念辨析。',
}

# 只做数学上明确或能由同份材料的清晰重复题干确认的整理；不静默改造原题。
REPAIRS = {
    '2012-1-1':r'系统输入为 $e(t)$，输出为 $r(t)=e(t)u(t)$。分别判断该系统是否线性、时不变、因果，并写出依据。',
    '2013-1-3':r'已知 $f(t)=\dfrac{\sin 4t}{t}$，求其连续时间傅里叶变换 $F(j\omega)$。',
    '2013-1-10':r'信号 $x(t)=\delta(3t)+u(3t)$。求双边拉普拉斯变换 $X(s)$ 及其收敛域。',
    '2014-1-6':r'信号 $x(t)=\delta(t)+u(t)$。求拉普拉斯变换 $X(s)$ 及其收敛域。',
    '2015-3':r'''已知

$$
x(t)=\begin{cases}t+1,&0\le t<1,\\2-t,&1\le t\le2,\\0,&\text{其他},\end{cases}
\qquad h(t)=\delta(t+2)+2\delta(t+1).
$$

按本专题的卷积任务求 $y(t)=x(t)*h(t)$，可写为移位叠加并画波形。

> 整理说明：源Markdown将运算号识别成点乘；本卡明确按卷积训练。断点取值按上式约定，仅在单点可能与原图不同，故不据断点孤立值评分。''',
    '2020-1-3':r'已知 $x(t)=\dfrac{\sin100\pi t}{\pi t}*\dfrac{\sin50\pi t}{\pi t}$，求 $X(j\omega)$。',
    '2020-1-4':r'已知 $x(t)$ 的最高角频率为 $\omega_m$。对 $x(t/2)$ 抽样，求通常低通采样条件下不混叠的临界最大采样间隔。',
    '2021-1-1':r'计算 $\displaystyle\int_{-\infty}^{t}e^{-2\tau}\delta(\tau)\,d\tau$。',
    '2021-1-6':r'''已知 $x(t)=t e^{-2t}u(t)$，其傅里叶变换为 $X(j\omega)$。

1. 求 $X(j\omega)$。
2. 求 $X(j2\omega)$ 的表达式。
3. 求 $X(j\omega-j)+X(j\omega+j)$ 的表达式。
4. 求 $j\omega X(j2\omega)$ 对应的时域信号。

> 整理说明：按原题四个运算重新排序；注意第2、3问要的是频域表达式，第4问用性质回到时域。''',
    '2022-10':r'已知 $x_1[n]=\delta[n]+\delta[n-1]$，$x_2[n]=\delta[n]+\delta[n-1]$，$x_3[n]=u[n]$，求 $x_1[n]*x_2[n]*x_3[n]$。',
    '2023-1-3':r'''已知 $x(t)=2\cos[\frac\pi6(t-3)]+3\sin[\frac\pi6(t+3)]$。求 $x(t)\delta(t-3)$。

A. $0$　 B. $2\delta(t-3)$　 C. $2$　 D. $3\delta(t-3)$''',
    '2023-1-4':r'''化简 $x_1(t+3)*x_2(t-1)$，其中星号为卷积。

A. $x_1(t)*x_2(t+3)$

B. $x_1(t)*x_2(t)$

C. $x_1(t+2)*x_2(t+2)$

D. $x_1(t)*x_2(t+2)$''',
    '2023-1-9':r'''令 $y_1[n]=x[2n]$，且

$$y_2[n]=\begin{cases}x[n/2],&n\text{为偶数},\\0,&n\text{为奇数}.\end{cases}$$

判断正确说法：

A. 若 $x[n]$ 周期，则 $y_1[n]$ 不周期。

B. 若 $y_1[n]$ 周期，则 $x[n]$ 不周期。

C. 若 $x[n]$ 周期，则 $y_2[n]$ 不周期。

D. 若 $y_2[n]$ 周期，则 $x[n]$ 周期。''',
    '2023-1-11':r'某LTI系统对输入 $x(t)$ 的零状态响应为 $y_{zs}(t)=4\dfrac{d}{dt}x(t-2)$。直接求系统函数 $H(s)$。原资料选择项疑似漏掉延时因子，本卡改为直接求解题，不记选择项得分。',
    '2023-3-9':r'''考虑LTI离散系统

$$H(z)=\frac{z^2-z}{z^2-1.5z-1}.$$

1. 写出输入输出关系的差分方程。
2. 假定系统稳定，求输入 $x[n]=u[n]$ 时的零状态输出 $y[n]$，明确采用的ROC。
3. 假定系统因果且初始静止，给定 $x[0..5]=\{1,0,1,-1,1,1\}$，并令 $x[n]=0\ (n<0)$，用递推求 $y[0..5]$。

> 整理说明：第3问将原题未写清的省略号序列改为前6点递推，并明确初始静止与负序号输入，仅把前6点作为训练范围；不假设之后输入值。''',
    '2024-1-2':r'''下列关于冲激函数的表达式，哪项不正确？其中 $a\ne0$。

A. $\delta(at)=\frac1a\delta(t)$

B. $x(t)\delta(t)=x(0)\delta(t)$

C. $\int_{-\infty}^{t}\delta(\tau)\,d\tau=u(t)$

D. $\delta(-t)=\delta(t)$''',
    '2024-1-5':r'已知实偶信号 $x(t)=E e^{-(t/2)^2}$，其中 $E$ 为实常数。其频谱是实偶、实奇、虚偶还是虚奇？（源资料误称该高斯信号为“矩形信号”，本卡只问频谱对称性。）',
    '2024-1-7':r'''LTI系统的频率响应为 $H(j\omega)=\dfrac1{(j\omega+3)^2}$。判断它可由几个一阶系统级联实现，并写出各子系统频响。

> 整理说明：源资料选项与阶次可能混乱，改为直接求解，保留原考点，不记选择项得分。''',
    '2024-1-13':r'已知 $X(z)=\mathcal Z\{x[n]\}$，求 $\mathcal Z\{x[n-2]\}$。',
    '2024-2-6':r'某因果LTI系统的输入输出关系为 $y^{\prime\prime}(t)+3y^\prime(t)+2y(t)=x(t)$。判断系统是低通、高通、带通还是带阻，并说明依据。',
    '2024-2-8':r'求 $x[n]=\sin(\frac{6\pi}{7}n+1)$ 的基本周期。（分母7取自同份材料的解析重复题干，原题区OCR识别成T。）',
    '2024-2-10':r'线性时不变离散系统具有因果性的充分必要条件是什么？用单位脉冲响应 $h[n]$ 表述；若用Z域表述，请写明适用前提。',
    '2024-3-1':r'''某因果LTI系统，在同一初始状态下，当输入 $x_1(t)=u(t)$ 时，全响应为 $y_1(t)=2e^{-t}u(t)$；当输入 $x_2(t)=\delta(t)$ 时，全响应为 $y_2(t)=\delta(t)$。

1. 求共同的零输入响应 $y_{zi}(t)$。
2. 在相同初始状态下，当 $x(t)=e^{-t}u(t)$ 时求全响应。

> 整理说明：指数按同份材料的清晰重复题干整理；本卡明确补充“因果LTI、同一初始状态”，作为响应分解训练。原题只写“线性系统”，缺少这些条件时不能直接保证上述反推唯一。''',
    '2025-2-6':r'某LTI系统的输入输出关系为 $y(t)=\int_{-\infty}^{t}e^{-(t-\tau)}x(\tau)\,d\tau$，求其单位冲激响应 $h(t)$。（核函数已按原题PDF第4页校正。）',
}

CHECKS = {
    '2012-1-1':r'线性、时变、因果。时移输入得到 $e(t-t_0)u(t)$，而移位输出为 $e(t-t_0)u(t-t_0)$，一般不同。',
    '2012-1-2':r'按题干最高角频率为 $\omega_m$：临界间隔分别为 $\pi/\omega_m$、$\pi/(2\omega_m)$。原解析有二倍因子错误；严格无混叠需考虑带边谱条件。',
    '2012-2':r'变量代换 $v=\tau-2$ 后，$y(t)=\int_{-\infty}^{t-2}e^{-(t-2-v)}x(v)\,dv$，所以 $h(t)=e^{-(t-2)}u(t-2)$；原解析有指数项错漏。',
    '2013-1-10':r'$X(s)=1/3+1/s$，ROC为 $\Re s>0$。原答案把 $1/s$ 识别成 $1/5$。',
    '2015-1-3':r'$y(t)=x(5t+2)$ 的最高角频率为 $500\pi$。临界采样间隔 $T_N=1/500=0.002\rm s$；周期不能大于临界值，原解析不等号方向有误。',
    '2015-3':r'本卡按卷积定义：$y(t)=x(t+2)+2x(t+1)$。不与 $x(t)h(t)$ 的冲激筛选结果混用。',
    '2017-1-2':r'若阶跃响应 $s(t)=e^{-at}u(t)$，则 $h(t)=\delta(t)-a e^{-at}u(t)$。新响应为 $s(t)+h(t)=\delta(t)+(1-a)e^{-at}u(t)$。原短答案疑似漏了 $\delta(t)$，应保留。',
    '2017-1-1':r'按题干所问顺序：无记忆“否”、线性“是”、因果“否”、稳定“是”。若输入有界为M，则输出绝对值不超过2M；反转支路会用到未来输入。原短答案含5项，不能直接按位置套到本题4个问题。',
    '2017-2-3':r'按所见题干，$X(s)=2(s+2)/[(s+1)(s+3)]$，$Y(s)=2/[(s+1)(s+2)]$，故 $H(s)=(s+3)/(s+2)^2$，而不是原解析中的 $1/(s+2)$。在取因果系统时 $h(t)=(1+t)e^{-2t}u(t)$，微分方程为 $y^{\prime\prime}+4y^\prime+4y=x^\prime+3x$。频响由 $s=j\omega$ 得到。',
    '2020-1-4':r'本卡明确采用题干 $x(t/2)$，最高角频率 $\omega_m/2$，临界间隔 $2\pi/\omega_m$。原解析混入了 $x(t/4)$ 的答案。',
    '2020-1-10':r'由题干 $x(t)=\delta(t+2)-\delta(t-2)$，$X(j\omega)=e^{j2\omega}-e^{-j2\omega}=2j\sin2\omega$。原短答案写成 $2\cos2\omega$，与题干不符。',
    '2020-4':'本题H(s)=(s-2)/[(s+2)(s+3)]的对应解析实际位于原文件“第三题解”，并非后面的“第四题解”。在零状态、因果系统及右边输入条件下，已知输出e^{-3t}u(t)时，X(s)=(s+2)/(s-2)=1+4/(s-2)，应有x(t)=δ(t)+4e^{2t}u(t)，ROC为Re(s)>2；原解析最后一行误写成衰减指数e^{-2t}，与上一行分式矛盾。原题未明确ROC，采用其他约定时须另行说明。',
    '2021-1-6':r'''令 $X(j\omega)=1/(2+j\omega)^2$。

- $X(j2\omega)=1/(2+j2\omega)^2$。
- 频移和为 $1/(2+j\omega-j)^2+1/(2+j\omega+j)^2$；也可先写成 $2x(t)\cos t$ 的变换。
- $X(j2\omega)$ 对应 $\frac12x(t/2)=\frac t4 e^{-t}u(t)$；再乘 $j\omega$ 对应求导，得到 $\frac14(1-t)e^{-t}u(t)$，因原函数在0处为0，无附加冲激项。''',
    '2021-2-1':r'若 $\delta^\prime$ 指对其自变量的分布导数，则 $\delta^\prime(2-t)=-\delta^\prime(t-2)$，结果为 $-x^\prime(t-2)$；若写的是 $d\delta(2-t)/dt$ 则符号不同。先确认题目约定，不能混用。',
    '2021-3-2':r'余弦调制应为 $F(j\omega)=\tfrac12[\Lambda(j(\omega-\omega_0))+\Lambda(j(\omega+\omega_0))]$，两项相加。三角脉冲具体宽度仍以原图/定义为准，原解析中间出现相减是错误。',
    '2021-3-4':r'原解析同时写出 $2\pi/T\ge2$ 与 $T\le1/\pi$，二者代数不一致。若前一频带条件成立，应得 $T\le\pi$；真正带宽须按原图确认，不据短答案评分。',
    '2022-7':r'本题未可靠给出ROC。$H(z)$极点为2、3：若取稳定系统则ROC为 $|z|<2$，若取因果系统则ROC为 $|z|>3$。两种条件会给出不同的 $h[n]$ 和阶跃响应，解答中必须声明假设。',
    '2023-1-11':r'按所见题干，$H(s)=4s e^{-2s}$。资料选项缺延时因子时，不能硬选 $4s$ 当完整答案。',
    '2023-1-1':r'选C：线性、时变、非因果。$t>0$ 时会使用 $4t>t$ 的未来输入；线性由对输入幅度的叠加直接验证。',
    '2023-1-12':r'选A：线性时变。两种时移顺序分别涉及 $x[|n|-n_0]$ 与 $x[|n-n_0|]$，一般不相等。',
    '2024-1-1':r'选B：线性时变。两个输入取值支路均对幅度线性，反转支路破坏时不变性。',
    '2024-1-12':r'选C：线性时变。自变量平方不改变幅度叠加性质；$x[n^2-n_0]$ 与 $x[(n-n_0)^2]$ 一般不同。',
    '2024-1-7':r'可取两个相同的一阶系统级联，每个频响为 $1/(j\omega+3)$。',
    '2024-2-8':r'基本周期为7，因为 $\frac{6\pi}{7}N=2k\pi$ 要求 $3N=7k$。',
    '2024-2-10':r'最直接的充要条件为 $h[n]=0\ (n<0)$。对通常的有理系统函数并满足右边序列等适用条件，可讨论最外极点之外的ROC及无穷远点；不要将“收敛域包含正无穷”作为未加前提的一般表述。',
    '2024-3-1':r'按本卡补全的训练条件，$Y_{zi}(s)=1/(s+1)$，$H(s)=s/(s+1)$，所以 $y_{zi}=e^{-t}u(t)$。新输入的 $Y_{zs}=s/(s+1)^2$，故 $y_{zs}=(1-t)e^{-t}u(t)$，全响应为 $(2-t)e^{-t}u(t)$。',
    '2025-1-9':r'对应有限长三角形信号，$s=0$为可去奇点，最大ROC覆盖整个有限s平面。用时移性质反变换可行，但原解析给出的 $\Re s>0$ 不是最大ROC。',
    '2025-2-6':r'已按PDF校正为卷积核 $e^{-(t-\tau)}$；结果为 $h(t)=e^{-t}u(t)$。',
    '2025-3-8':r'稳定实系数LTI系统可使用正弦稳态幅相法；相位应正确处理象限/分支，可写为复数辐角。原解析不能据不完整arctan表达式否定该方法。',
    '2025-3-9':r'$H(z)=z/(z+1/2)$，稳定条件下ROC为 $|z|>1/2$；阶跃输入得到的 $Y(z)$ ROC为 $|z|>1$。$y[n]=[2/3+(1/3)(-1/2)^n]u[n]$，原解析中间符号有错漏。',
}

SUPP = {
 'B01':dict(title='矩形脉冲的连续卷积',topic='C',question=r'设 $x(t)=h(t)=u(t)-u(t-1)$。求 $y(t)=x(t)*h(t)$，写出分段表达式并画图。',answer=r'$y(t)=0$（$t<0$或$t>2$）；$y(t)=t$（$0\le t\le1$）；$y(t)=2-t$（$1<t\le2$）。积分等于两个区间 $[0,1]$、$[t-1,t]$ 的重叠长度。'),
 'B02':dict(title='微分方程的初始跳变',topic='H',question=r'已知 $y^{\prime\prime}+3y^\prime+2y=x^\prime+3x$，$x(t)=u(t)$，$y(0^-)=1$，$y^\prime(0^-)=0$。求 $y(0^+)$、$y^\prime(0^+)$，说明匹配了哪些冲激项。',answer=r'右端为 $\delta(t)+3u(t)$，没有 $\delta^\prime(t)$。匹配 $\delta^\prime$ 得 $[y]=0$，匹配 $\delta$ 得 $[y^\prime]+3[y]=1$。所以 $y(0^+)=1$、$y^\prime(0^+)=1$。'),
 'B03':dict(title='傅里叶尺度、时移与调制组合',topic='D',question=r'已知 $x(t)=e^{-t}u(t)$，$y(t)=x(2t-4)e^{j3t}$。用变换性质求 $Y(j\omega)$。',answer=r'$Y(j\omega)=e^{-j2(\omega-3)}/[2+j(\omega-3)]$。先把 $x(2t-4)$ 写成缩放后延迟2，再做频移；尺度因子不能遗漏。'),
 'B04':dict(title='压缩并调制后的采样周期',topic='F',question=r'实低通信号 $x(t)$ 的最高角频率为 $3\pi\ \rm rad/s$。设 $y(t)=x(2t)\cos(10\pi t)$，按通常低通采样准则求临界最大采样间隔。',answer=r'压缩后带宽为 $6\pi$，余弦搬移后最高角频率为 $16\pi$，故临界采样角频率 $32\pi$、临界间隔 $1/16\rm s$。不采用带通欠采样技巧。'),
 'B05':dict(title='完整二阶零输入、零状态与全响应',topic='H',question=r'因果LTI系统满足 $y^{\prime\prime}+3y^\prime+2y=x$，$y(0^-)=1$，$y^\prime(0^-)=0$，输入为 $x(t)=e^{-3t}u(t)$。求 $H(s)$、$h(t)$、$y_{zi}(t)$、$y_{zs}(t)$、$y(t)$。',answer=r'''$H(s)=1/[(s+1)(s+2)]$，ROC为 $\Re s>-1$；$h(t)=(e^{-t}-e^{-2t})u(t)$。

$y_{zi}(t)=(2e^{-t}-e^{-2t})u(t)$。

$y_{zs}(t)=(\tfrac12e^{-t}-e^{-2t}+\tfrac12e^{-3t})u(t)$。

$y(t)=(\tfrac52e^{-t}-2e^{-2t}+\tfrac12e^{-3t})u(t)$。核对 $y(0^+)=1$、$y^\prime(0^+)=0$。'''),
 'B06':dict(title='稳定与因果约束下的三种ROC',topic='G',question=r'已知 $H(s)=1/[(s-1)(s+2)]$。列出全部可能ROC及各自 $h(t)$，分别判断因果性与BIBO稳定性。',answer=r'''先写 $H(s)=\frac13[1/(s-1)-1/(s+2)]$。

- $\Re s>1$：$h=\frac13(e^t-e^{-2t})u(t)$，因果、不稳定。
- $-2<\Re s<1$：$h=-\frac13e^tu(-t)-\frac13e^{-2t}u(t)$，非因果、稳定。
- $\Re s<-2$：$h=\frac13(-e^t+e^{-2t})u(-t)$，非因果、不稳定。'''),
 'B07':dict(title='一阶差分系统的指数输入响应',topic='K',question=r'因果系统满足 $y[n]-\frac14y[n-1]=x[n]$，初始静止。求 $H(z)$、ROC、$h[n]$、$H(e^{j\omega})$。再求 $x[n]=(\frac12)^nu[n]$ 时的输出。',answer=r'''$H(z)=1/(1-\frac14z^{-1})$，ROC为 $|z|>1/4$；$h[n]=(1/4)^nu[n]$。

$H(e^{j\omega})=1/(1-\frac14e^{-j\omega})$。

$Y(z)=2/(1-\frac12z^{-1})-1/(1-\frac14z^{-1})$，所以 $y[n]=[2(1/2)^n-(1/4)^n]u[n]$。可核 $y[0]=1$。'''),
 'B08':dict(title='有限序列卷积与原点',topic='I',question=r'已知 $x[0..2]=\{1,2,1\}$，$h[0..1]=\{1,-1\}$，其他处均为0。求线性卷积，标出非零区间。',answer=r'$y[0..3]=\{1,1,-1,-1\}$，其他为0。用多项式 $(1+2q+q^2)(1-q)=1+q-q^2-q^3$ 交叉检查。'),
 'B09':dict(title='Parseval与能量条件求参数',topic='D',question=r'设 $x(t)=A(e^{-t}-e^{-2t})u(t)$，$A\ge0$，且 $\int_{-\infty}^{\infty}|x(t)|^2dt=1$。求 $A$、$X(j\omega)$，再求 $\int_{-\infty}^{\infty}|X(j\omega)|^2d\omega$。',answer=r'能量积分为 $A^2(1/2-2/3+1/4)=A^2/12$，故 $A=2\sqrt3$；$X(j\omega)=2\sqrt3/[(1+j\omega)(2+j\omega)]$；由Parseval，频域平方积分为 $2\pi$。'),
 'B10':dict(title='n乘指数序列的DTFT',topic='J',question=r'设 $x[n]=na^nu[n]$，$0<a<1$，求 $X(e^{j\omega})$，说明其存在性与周期性。',answer=r'令 $q=ae^{-j\omega}$，$\sum_{n=0}^\infty nq^n=q/(1-q)^2$，故 $X(e^{j\omega})=ae^{-j\omega}/(1-ae^{-j\omega})^2$。序列绝对可和，DTFT存在，且频谱以 $2\pi$ 为周期。'),
 'B11':dict(title='终值定理适用条件辨析',topic='G',question=r'分别判断 $X_1(s)=1/[s(s+2)]$、$X_2(s)=1/[s(s^2+1)]$ 对应因果信号的终值是否存在。先检查条件，再求值或说明不存在的理由。',answer=r'$x_1(t)=\tfrac12(1-e^{-2t})u(t)$，终值为 $1/2$，$sX_1(s)$ 的极点在左半平面。$x_2(t)=(1-\cos t)u(t)$，持续振荡，终值不存在；$sX_2(s)$ 有虚轴极点，不能将 $\lim_{s\to0}sX_2(s)$ 当作终值。'),
}

DAY_DATA = [
 # 日号，主题，必做，选做，知识/方法清单，验收
 (1,'系统性质与基线诊断','2012-1-1 2017-1-1 2023-1-1 2024-1-1 2023-1-12 2024-1-12','2023-1-3 2023-1-4 2023-1-8 2023-2-1 2023-2-3 2023-2-8 2023-2-12 2023-2-13','叠加与齐次；两种时移顺序；未来输入；有界输入对应有界输出','性质必做6题至少5题独立正确；诊断选题只标会/不会，不估150分。'),
 (2,'冲激与阶跃及波形运算','2020-1-1 2021-1-1 2021-1-2 2015-2-1 2013-2-1','2021-2-1','筛选与缩放；冲激卷积时移；冲激导数；反转缩放和平移','能写对时移方向、幅度因子和冲激权重；有歧义的导数题只作辨析。'),
 (3,'连续卷积与图形支撑','B01 2021-1-4 2015-3 2014-1-2','','积分上下限；支撑区间；冲激移位；串并联h(t)','B01分段与图像正确；至少独立完成一道图形卷积/系统组合题。'),
 (4,'LTI叠加与阶跃响应','2013-2-2 2015-2-2 2017-1-2 2020-1-5','2023-1-2 2023-2-6 2024-2-4','把输入分解成平移叠加；h(t)=阶跃响应导数；保留跳变冲激','能由阶跃响应求h(t)，并解出一种新输入响应；复测基础题至少8/10。'),
 (5,'傅里叶基本对与频谱对称性','2012-1-3 2012-1-4 2013-1-3 2014-1-3 2014-1-4 2020-1-10','2023-1-8 2024-1-5','变换归一化；δ/常量/复指数；矩形与sinc；实奇偶和频谱','不查表写对6个基本变换；正弦冲激谱的j与正负号正确。'),
 (6,'傅里叶性质组合','2012-1-6 2020-1-6 2020-1-8 2021-1-6 B03','2023-1-5','时移反转；尺度幅度；时域微分；频移调制','B03独立完成；复合性质先拆成步骤，保留2π与尺度系数。'),
 (7,'频谱卷积与傅里叶级数波形','2014-2-2 2020-1-3 2020-2-2','2012-3 2017-2-2','时乘频卷；时卷频乘；支撑端点；偶对称和半波反对称','独立画出两矩形谱卷积；两道谐波补图选一道完成。'),
 (8,'理想滤波与特征函数响应','2013-4 2015-4 2020-3 2020-1-11 2022-8','2024-1-7 2024-1-10','Y=HX；按频点代入；线性相位延迟；全通与无失真','会求正弦输出；能说明全通不必无失真；各频率的幅相不漏。'),
 (9,'带宽与奈奎斯特采样','2012-1-2 2013-1-8 2014-1-5 2015-1-3 2015-1-6 2017-1-6 2022-3','2020-1-4 B04','尺度与平方后的支撑；Hz/rad每秒换算；采样率与采样间隔','必做7题至少6题正确；不等号方向正确；始终先求最高频率。'),
 (10,'调制解调与抽样频谱','2014-4 2021-2-2','2021-3-4 2013-6','余弦频谱搬移及1/2；滤波截取；抽样谱复制','每个框图节点都有频带与幅度；待核数值不用于自评分。'),
 (11,'拉普拉斯基本对与部分分式','2012-1-5 2013-1-10 2014-1-6 2021-1-7','2023-2-8 2023-2-9','单边与双边；δ及导数；指数和t乘指数；分式展开；时移','不查表完成基本逆变换；每题注明题设或采用的ROC。'),
 (12,'ROC与双边逆变换','2013-1-6 2013-1-9 2015-1-7 2012-6','B06','极点位置；左右边指数；稳定看虚轴；因果看支撑','枚举ROC不漏；双边表达式中的左边负号正确。'),
 (13,'系统函数与输入输出反求','2020-4 2014-3','2022-5 2013-5','零状态下Y=HX；正求输出反求输入；框图及微分方程','正向、反向各独立完成一次；重复同结构题不当作陌生题成绩。'),
 (14,'零输入零状态与初始跳变','2022-6 B02','2023-3-3 B05','先求H和h；初态产生零输入；单边变换初态项；0-/0+','标准二阶题完成H、h、两种响应与全响应；B02两项初值正确。'),
 (15,'零极点构造与增益约束','2014-5 2023-3-5','2015-5 2021-3-3','分子分母因子；H(0)、H(∞)定增益；ROC筛选；约消','先完成标准零极点题；多条件反构造只需先列约束。'),
 (16,'连续系统综合与初终值','2023-2-10 B11 B06','B05 2020-6','初终值适用条件；指数特征函数；连续系统六步模板','终值先检查极点；ROC与因果/稳定对应正确；至少一道计算完整正确。'),
 (17,'离散序列周期与线性卷积','2022-10 2023-2-12 2023-2-13 2024-2-9 2024-3-6','B08 2023-1-9 2024-2-8','最小正整数周期；原点；卷积长度；有限序列与冲激','有限卷积的起点、长度、系数都对；能求离散基本周期。'),
 (18,'DTFT基本对与性质','2022-4 2023-1-13 2023-1-14 B10','2023-3-7','2π周期；指数序列；n乘对应频域导数；负序号起点','B10独立完成；复杂起点题分成有限项与右边序列。'),
 (19,'Z变换ROC与逆变换','2023-1-15 2023-2-14 2023-2-15 2024-1-13 2024-1-14 2024-1-15','','环状ROC；左右边序列；单位圆；有限序列的0/∞端点','不能把连续半平面规则直接抄到Z域；给域后能写出对应序列。'),
 (20,'差分方程与离散频响','2023-3-8 2024-3-7','2022-7 B07','差分方程转H(z)；因果选ROC；逆变换；代单位圆','完成一阶递归系统的H、h、频响与输出；每次声明ROC。'),
 (21,'离散阶跃响应与稳定因果','2024-3-8 2023-3-9','','阶跃响应作差；稳定与因果分别讨论；Z域输出；初始静止递推','两道题先完成(1)(2)，再做长递推；不能把稳定直接等同因果。'),
 (22,'连续离散对照与模板验收','B07 2022-11 B08','B10 B06','虚轴对单位圆；微分对差分；全响应不是纯叠加；卷积起点','B07闭卷完整正确；离散卷积、ROC、DTFT各有独立正确样题。'),
 (23,'2023整卷限时训练','@2023','','限时180分钟；已见题标记；先易后难','只作为结构训练；保留每题作答和用时，材料待核题不计自评分。'),
 (24,'2023错题订正与再测','2023-3-3 2023-3-5 2023-3-9','2023-3-2 2023-3-7','先按D23记录挑错题；定位首个错误步骤；隔题再做','三道默认题仅为无错题记录时的备选；有记录则优先重做实际错题。'),
 (25,'2024整卷限时训练','@2024','','限时180分钟；已见题与首次题分开','检查连续响应、调制框图和离散计算能否按时完成。'),
 (26,'2024订正与最弱模板修补','2024-3-1 2024-3-5 2024-3-7','B02 B05 B06 B07','先按D25记录换题；补标准模板；检查支撑、ROC和初态','回收能做的标准题；若实际错题不同，以实际记录替换默认题。'),
 (27,'混合迁移训练','2012-1-1 2014-1-3 2015-1-6 2020-1-11 2021-1-7 2023-1-13 B04 B08 B05 B07','','小题60分钟；连续离散计算80分钟；订正40分钟','小题目标85%；B05/B07改变过往题目数据，仍需完整独立作答。'),
 (28,'2025整卷首次限时','@2025','','180分钟闭卷；此前先不翻本卷题卡与解析','记录已见/未见和材料改编项；保持原年份原题号便于回查。'),
 (29,'2025订正与能量全通专题','2025-3-3 2025-3-6 2025-3-9','B09 2025-1-10','先按D28实际错题订正；Parseval；全通相位；H与Y的ROC','至少追回一个错题模板；原解析错误不能作为自己的错因。'),
 (30,'最后复测与薄弱点收口','B11 B06 B07 B09','B05 B10','优先复测实际错题；公式和条件卡；连续离散各一道','能独立完成标准题；只留明确薄弱点，不新增大章。'),
]

STAGE_TESTS = {
    4:'2012-1-1 2017-1-1 2023-1-1 2024-1-1 2023-1-12 2024-1-12 2020-1-1 2021-1-1 2021-1-2 2017-1-2',
    10:'2014-1-3 2014-1-4 2020-1-10 2023-1-8 2012-1-6 2020-1-6 2012-1-2 2015-1-3 2014-1-5 2020-1-11',
}

def expand(ids):
    out=[]
    for ident in ids.split():
        if ident.startswith('@'):
            year=int(ident[1:]);out.extend(key(r['year'],r['question']) for r in ROWS if r['year']==year)
        else: out.append(ident)
    assert len(out)==len(set(out)),out
    assert all(i in BY_ID or i in SUPP for i in out),out
    return out

def title(ident):
    if ident in SUPP:return f"{ident} · 自编补充 · {SUPP[ident]['title']}"
    r=BY_ID[ident]
    return f"{r['year']} {r['question']} · {r['kind']} · {r['summary']}"

def clean_images(text,prefix):
    return re.sub(r'(?P<lead>\]\(|src=[\"\'])images/',lambda m:m.group('lead')+prefix+'md/images/',text)

def extract_stems(rows):
    stems={}
    for year in sorted({r['year'] for r in rows}):
        source=(BASE/'md'/f'{year}.md').read_text(encoding='utf-8')
        lines=source.splitlines(keepends=True)
        offsets=[0]
        for line in lines: offsets.append(offsets[-1]+len(line))
        yr=[r for r in rows if r['year']==year]
        starts=[]
        for r in yr:
            off=offsets[r['line']-1]
            if year==2017 and r['question']=='二-4':off+=lines[r['line']-1].index('4、如图4')
            starts.append(off)
        last=source.find('## 二、参考答案与解析') if year <= 2025 else -1
        if last<0:last=len(source)
        for n,r in enumerate(yr):
            ident=key(year,r['question'])
            end=starts[n+1] if n+1<len(starts) else last
            chunk=source[starts[n]:end].strip()
            if year==2025:
                mark=re.search(r'【(?:答案|解析)】',chunk)
                if mark:
                    ANSWER_LINES.setdefault(year,{})[r['question']]=source[:starts[n]+mark.start()].count('\n')+1
                    chunk=chunk[:mark.start()].rstrip()
                    chunk=re.sub(r'(?:\n|^)#{1,6}\s*$','',chunk).strip()
                # 两题在“解析”标签前已经开始解题，按明确的设问终点截断。
                if r['question']=='三-5':
                    chunk=chunk.split('(1)对微分方程作拉普拉斯变换')[0].strip()
                if r['question']=='三-9':
                    chunk=chunk.split('(1) $')[0].strip()
            if year == 2026:
                # 分节标题位于上一题和下一题之间，仅剔除题尾的卷面分节标题。
                chunk = re.sub(r'\n##[ \t]+[一二三四五六七八九十]+[、．.][^\n]*\Z', '', chunk).rstrip()
            if year <= 2025:
                # 旧卷整理时删除下一大类标题，保留题内的小问标题。
                chunk=re.sub(r'(?m)^#{1,6}\s*[一二三四五六七八九十]+、(?:选择题|填空题|画图题|计算题)?\s*$','',chunk)
                chunk=re.sub(r'(?m)^#{1,6}\s*([123]、)',r'\1',chunk)
            chunk=chunk.strip()
            if ident in REPAIRS:chunk=REPAIRS[ident]
            if ident=='2023-3-1':
                chunk+='\n\n> 此系统图从同份材料的解析题干区补回，图片仅含题设框图。\n\n![](images/2023/9ca2066127b8556f5043f83305b27e62018e91f7584eb760c722317b0d6f1b75.jpg)'
            assert chunk,(ident,'empty stem')
            assert not re.search(r'【(?:答案|解析)】|参考答案与解析',chunk),(ident,'answer leak')
            stems[ident]=chunk
    return stems

def entry_day(r):
    """未进必做的题按主考点与关键词放入拓展池；2025全部保留到D28。"""
    if r['year']==2025:return 28
    t=r['primary'];s=r['summary']
    if t=='A':return 2
    if t=='B':return 1
    if t=='C':return 4 if any(w in s for w in ['阶跃','叠加','组合','积分器']) else 3
    if t=='D':
        if any(w in s for w in ['级数','谐波','谱线','sinc','矩形','积分','能量']):return 7
        return 6 if any(w in s for w in ['尺度','频移','微分','反转','实部','偶部']) else 5
    if t=='E':return 8
    if t=='F':return 9 if any(w in s for w in ['采样','抽样','奈奎斯特']) else 10
    if t=='G':
        if any(w in s for w in ['零极点','构造','增益','条件']):return 15
        if any(w in s for w in ['ROC','收敛','双边','左右边']):return 12
        if any(w in s for w in ['输入输出','反求','方程','框图','输出']):return 13
        if any(w in s for w in ['初值','终值','特征']):return 16
        return 11
    if t=='H':return 14
    if t=='I':return 22 if '全响应' in s else 17
    if t=='J':return 18
    if t=='K':return 20 if any(w in s for w in ['差分','频响','递归']) else 19
    raise ValueError(t)

HINTS={
 'A':'先辨认是点乘、卷积还是求导；再检查缩放因子与信号支撑。',
 'B':'分别检验叠加、两种时移顺序、是否用未来输入，以及有界输入的输出界。',
 'C':'先写卷积积分/系统连接关系；用支撑确定区间，遇到冲激先化为移位。',
 'D':'先选基本变换对；把尺度、平移、微分、调制逐步分开，并检查归一化常数。',
 'E':'先判断可按频点代入还是需要Y=HX；检查幅值与相位，最后回到时域。',
 'F':'先标每步频谱支撑和幅度；先求新最高频率，再换算采样率/间隔。',
 'G':'先分解有理式并标极点；再利用题设定ROC或增益；最后按左右边反变换。',
 'H':'把零输入与零状态分开列式；初态项进入单边变换，H(s)在零状态下定义。',
 'I':'先标n=0和支撑；周期须为最小正整数，卷积逐项核对起点与长度。',
 'J':'从DTFT定义或指数序列基本对出发；检查起始下标和2π周期。',
 'K':'零状态下把差分方程转H(z)；按因果/稳定条件定ROC，再求h、频响或输出。',
}

def answer_entry(ident):
    if ident in SUPP:
        return ['## '+title(ident),'','<a id="'+ident+'"></a>','',SUPP[ident]['answer'],'',f'[返回题卡](题目卡/{ident}.md)','']
    r=BY_ID[ident]
    block=['## '+title(ident),'','<a id="'+ident+'"></a>','']
    if ident in PENDING:block += ['> 待核材料：'+PENDING[ident],'']
    if ident in CHECKS:block += ['**核对说明 / 已校正结果**','',CHECKS[ident],'']
    if ident == '2020-4':
        review = relative(ROOT / '历史' / 'S系列' / '冲刺学习' / 'S03' / '答案.md', OUT)
        line = ANSWER_LINES[2020]['四']
        block += [f'[查看对应原参考解析：2020年“第三题解”，L{line}]({source_link(r, answer=True)})。完整因果训练与推导见[S03答案]({review})。', '']
    elif r['question'] in ANSWER_LINES.get(r['year'],{}):
        line=ANSWER_LINES[r['year']][r['question']]
        block += [f"[查看原参考解析：{r['year']}年 {r['question']}，L{line}]({source_link(r,answer=True)})。部分老卷画图题共用解析段，进入后按本题号查找。",'']
    else:
        block += [f"[回到源文件]({source_link(r)})。现有资料未找到可靠的独立解析入口，不将下一题答案当作本题答案。",'']
    if r['note']:block += ['原材料备注：'+r['note'],'']
    block += [f'[返回题卡](题目卡/{ident}.md)','']
    return block

def question_block(ident, stems, location='board', task=None):
    r=BY_ID.get(ident)
    folder=location=='card'
    directory = OUT / '题目卡' if folder else ARCHIVE
    prefix = relative(BASE, directory) + '/'
    stem=SUPP[ident]['question'] if ident in SUPP else stems[ident]
    parts=[]
    if task:parts += ['**本日范围：** '+task,'']
    if ident in PENDING:parts += ['> **材料待核 / 不计验收：** '+PENDING[ident],'']
    if ident in REPAIRS:parts += ['> 整理题干：已修正可确认的OCR错误或补全设问；改为直接求解/专题训练的地方在题内说明。原文可由来源链接回查。','']
    parts += [clean_images(stem,prefix),'']
    if r:
        parts += [f"来源：[{r['year']}年 {r['question']}，L{r['line']}]({source_link(r, folder=directory)})；主考点：{TOPICS[r['primary']]}。",'']
    else:parts += ['来源：自编补充题，用于变式或替代待核材料；不计入214道真题。','']
    base=relative(OUT, directory) + '/'
    parts += ['**作答区**','', '> 我的推导 / 图形 / 答案：','>','> 用时：____分钟；首次/已见：____；独立完成/部分完成/未完成：____。','',
              '- [ ] 已独立作答','- [ ] 已核对条件、符号、系数和支撑','- [ ] 错题已登记，安排D+2、D+7复测','',
              '<details>','<summary>卡住时查看起手提示</summary>','',HINTS[SUPP[ident]['topic'] if ident in SUPP else r['primary']],'','</details>','',
              f'[做完后查看核对说明及原解析]({base}解析索引.md#{ident})']
    if not folder:parts += [f' · [单题卡]({base}题目卡/{ident}.md)']
    parts += ['']
    return '\n'.join(parts)

def build_legacy():
    legacy = {i:r for i,r in BY_ID.items() if r['year'] <= 2025}
    stems=extract_stems(legacy.values())
    required={d[0]:expand(d[2]) for d in DAY_DATA}
    optional={d[0]:expand(d[3]) for d in DAY_DATA}
    primaryday={}
    for d in DAY_DATA:
        for ident in required[d[0]]:primaryday.setdefault(ident,d[0])
    for ident,r in legacy.items():primaryday.setdefault(ident,entry_day(r))
    for ident in SUPP:assert ident in primaryday,(ident,'supplement without required day')
    pools=defaultdict(list)
    for ident,r in legacy.items():
        day=entry_day(r)
        if ident not in required[day] and ident not in optional[day]:pools[day].append(ident)

    # 独立题卡：保留全部214题与11道明确标识的自编题。
    for ident in [*legacy,*SUPP]:
        day=primaryday[ident]
        text=f'# {title(ident)}\n\n[历史总任务板](../{DAYS_FROM_BANK}/00_总任务板.md) · [首次任务 D{day}](../{DAYS_FROM_BANK}/D{day}.md) · [专题总索引](../专题索引.md)\n\n'
        if ident.startswith('2025-'):text+='> 本卷建议保留到D28首次限时训练，提前查看请在作答时标记“已见”。\n\n'
        emit(f'题目卡/{ident}.md',text+question_block(ident,stems,'card'))

    # 解析按题号集中，答案与练习题干分开；仅对列明题目给出复核结果。
    ans=['# 解析索引与核对说明','',f'[专题索引](专题索引.md) · [历史总任务板]({DAYS_FROM_BANK}/00_总任务板.md)','','先独立作答，再按编号查此页。214道真题全部提供来源入口；原解析不是逐题重写的标准答案，仍可能有OCR和方法错误。列有“核对说明”的项目给出已确认的纠正；11道自编题提供独立参考答案。', '',
         '2025相关内容位于后部，旧日程将其安排在D28。2023—2026卷的[逐题训练估分](../复习分析/逐题考点索引.md)按老师约数折算，原解析未给官方逐题评分细则。标准Markdown阅读器若不支持源文件行号锚点，打开文件后按年份、题号及L行号定位。','']
    for ident in [*legacy,*SUPP]:ans+=answer_entry(ident)
    emit('解析索引.md','\n'.join(ans))

    # 每天直接嵌入必做题干和题设图片，不要求先翻源卷。
    for day,theme,_,_,knowledge,accept in DAY_DATA:
        req=required[day];opt=optional[day]
        nav=[]
        if day>1:nav.append(f'[← D{day-1}](D{day-1}.md)')
        nav.append('[总任务板](00_总任务板.md)')
        if day<30:nav.append(f'[D{day+1} →](D{day+1}.md)')
        lines=[f'# D{day} · {theme}','',' · '.join(nav),'', '**今日目标：** '+accept,'',
               f'必做{len(req)}题；指定选做{len(opt)}题。同题在复测/整卷中重复出现时沿用原编号，不另算新题。','',
               '## 任务板','', '- [ ] 闭卷回忆到期错题和前置公式','- [ ] 完成下列知识清单','- [ ] 独立完成必做题并记录用时','- [ ] 对照解析入口订正','- [ ] 登记实际错题并设置D+2、D+7复测','',
               '## 必备知识与方法','']
        if day in (1, 2):
            note = '下方保留原题目任务板，方便回查真题。' if day == 1 else '学习包保留下方5道必做题，补充缩放、求导训练；下方仍保留原题目任务板，方便回查真题。'
            lines[2:2]=[f'**独立学习入口：[D{day}工作文件夹：知识点 → 参考详解 → 独立练习 → 答案](../D{day}/学习.md)。** {note}','']
        lines+=['- [ ] '+s for s in knowledge.split('；')]
        if day in [23,25,28]:
            lines+=['','## 限时规则','','本日180分钟只用于闭卷作答，订正放在次日。选择/填空先做，计算题写出可确定步骤；材料待核题不计诊断对错。']
        elif day in [24,26,29,30]:
            lines+=['','## 订正 / 复测规则','','先用[错题复测板](错题复测板.md)挑选自己的实际错题。下面题目是默认重点；若实际错题不同，优先替换对应题卡，既往完整正确的题不必重复抄。']
        else:lines+=['','## 180分钟安排','','20分钟回忆与复测 → 40分钟补当天概念 → 90分钟独立练题 → 30分钟订正。拓展池为备用，不要求一天清空。']
        if day==1:lines+=['','诊断选题放在必做后：可先限时45分钟抽做，尚未学到的题只记录短板，不要求当日全部学会。']
        lines+=['','## 必做清单','','| 完成 | 编号 | 任务 |','|---|---|---|']
        for ident in req:lines += [f'| [ ] | [{ident}](#{ident}) | {title(ident)}'+('【待核】' if ident in PENDING else '')+' |']
        for n,ident in enumerate(req,1):
            lines += ['',f'<a id="{ident}"></a>','',f'## 必做 {n} · {title(ident)}','',question_block(ident,stems)]
        lines+=['','## 指定选做 / 变式入口','']
        if opt:
            lines+=['- [ ] ['+title(i)+f']({BANK_FROM_DAYS}/题目卡/{i}.md)'+('【待核，只作辨析】' if i in PENDING else '') for i in opt]
        else:lines+=['无额外指定题。先完成必做及实际错题复测。']
        if pools[day] and day<23:
            lines+=['','## 同专题拓展池（不计当日必做量）','', '完成必做仍有余力时按薄弱点选1—2题；待核题先不纳入验收。','']
            lines+=['- [ ] ['+title(i)+f']({BANK_FROM_DAYS}/题目卡/{i}.md)'+('【待核】' if i in PENDING else '') for i in pools[day]]
        if day in STAGE_TESTS:
            lines+=['','## 阶段复测：固定10题','','以下为已学题的闭卷复测，计入当天练习/复测时段，不额外增加3小时以外的学习时间；目标至少8/10。先遮住之前作答，做完再查看解析。','']
            lines+=['- [ ] ['+title(i)+f']({BANK_FROM_DAYS}/题目卡/{i}.md)' for i in expand(STAGE_TESTS[day])]
        lines+=['','## 今日收口','','- [ ] 达到今日目标；未达到时记录具体模板','- [ ] 至少写下一条本日易错条件','',
                '| 必做完成 | 独立正确 | 部分完成 | 未完成 | 待核排除 | 总用时 |','|---|---|---|---|---|---|','| / | / | / | / | / | 分钟 |','',
                '今日最弱模板：____。下一次复测：D____ / D____。','',
                f'[登记错题](错题复测板.md) · [解析索引]({BANK_FROM_DAYS}/解析索引.md) · [回总任务板](00_总任务板.md)']
        emit(f'D{day}.md','\n'.join(lines))

    readme=['# 30天专题题库 · 总任务板','','现行五板块学习：' + study_links(ARCHIVE), '', f'[从D1开始](D1.md) · [按专题找题]({BANK_FROM_DAYS}/专题索引.md) · [错题复测](错题复测板.md) · [材料待核]({BANK_FROM_DAYS}/材料待核清单.md) · [解析索引]({BANK_FROM_DAYS}/解析索引.md)','',
            '**规模：214道真题 + 11道自编补充题。** 每天的必做题已嵌入题干和题设图片；每题另有独立题卡。保留年份、原题号、源文件行号，不把复测重复次数当成新题数。','',
            '按每天3小时使用。先做必做，再订正；拓展池按薄弱点选题，不要求清空。答案以独立页面链接提供，题内只有默认收起的起手提示。作答可写在每天的“作答区”，也可只在题卡写一份并在任务板记录完成。两处作答区不会自动同步。','',
            '题干整理以原材料为基础；能确定的OCR错误和设问补充已标“整理题干”，改编运算/选项的题也会明示。材料待核题保留入库，但不作达标扣分项。原解析未全部重新证明，已知冲突可在解析索引查看纠正。','',
            '2025卷保留到D28，题卡与索引仍可打开；提前看过请标“已见”。2023—2026卷可按老师约数作训练估分。完成率另计，官方单题评分细则待核。','',
            '## D1—D30任务板','','| 完成 | 日程 | 专题任务 | 必做数量 | 核心结果 |','|---|---|---|---:|---|']
    for day,theme,_,_,_,accept in DAY_DATA:
        if day==1:
            readme += [f'| [ ] | [D1](../D{day}/学习.md) | 系统性质：独立学习与练习包 | 10道练习＋6组例题 | 学定义、看详解、独立练习并订正；原题板仍在D1.md。 |']
        elif day==2:
            readme += ['| [ ] | [D2](../D2/学习.md) | 冲激、阶跃与波形：独立学习与练习包 | 10道练习＋6组例题 | 保留原5道必做，补充缩放与求导；至少16/20，图形关键点订正正确；歧义题只作辨析。 |']
        else:
            readme += [f'| [ ] | [D{day}](D{day}.md) | {theme} | {len(required[day])} | {accept} |']
    analysis = relative(HERE, ARCHIVE)
    readme+=['','## 使用顺序','','1. 打开当日D文件，勾选知识清单，先独立写必做题。','2. 做完点击“核对说明及原解析”，按真题题号定位；已知解析错误以核对说明为准。','3. 把真实错题记入错题复测板，D+2、D+7重新独立作答。','4. 订正日优先替换为实际错题；整卷日保留已见题标记。','',
             '基础进度：D1—D4；连续傅里叶与应用：D5—D10；连续系统计算：D11—D16；离散系统：D17—D22；限时与订正：D23—D30。','',
             '## 来源与维护','',f'[各年训练配分]({analysis}/题型与考点统计表.md) · [近五年高频考点分值覆盖]({analysis}/近五年高频考点分值覆盖.md) · [已停用配分报告]({analysis}/2026配分与近四年对照.md) · [截至2025卷的考频分析]({analysis}/考频分析与复习重点.md) · [原30天计划](../30天重点复习计划.md) · [逐题底表]({analysis}/逐题考点索引.md)','',
             f'原真题与解析文件没有改动。题库由[生成脚本]({analysis}/生成专题题库.py)生成；重复运行默认拒绝覆盖。使用`--force`会覆盖题库中的勾选和手写作答，需先备份。题库采用普通Markdown，建议在支持数学公式和本地图片的编辑器中阅读。源文件行号锚点若不能跳转，可按题号搜索。']
    emit('00_总任务板.md','\n'.join(readme))

    ix=['# 专题索引','','现行五板块学习：' + study_links(OUT), '', f'[解析索引](解析索引.md) · [材料待核](材料待核清单.md) · [历史总任务板]({DAYS_FROM_BANK}/00_总任务板.md)','','每题只按主考点列一次；附带考点在原统计底表可查。旧日程将2025题目安排在D28。214道真题均有题干卡，11道自编题单列。','']
    for t,name in TOPICS.items():
        items=[(i,r) for i,r in legacy.items() if r['primary']==t]
        ix += [f'## {t} · {name} · {len(items)}题','','| 编号 | 题目 | 首次必做/专题入口 | 状态 |','|---|---|---|---|']
        for ident,r in items:ix += [f'| {ident} | [{title(ident)}](题目卡/{ident}.md) | [D{primaryday[ident]}]({DAYS_FROM_BANK}/D{primaryday[ident]}.md) | '+('材料待核' if ident in PENDING else '整理题干' if ident in REPAIRS else '保留原题干')+' |']
        ix+=['']
    ix+=['## 自编补充题（不计入真题考频）','']
    ix+=['- ['+title(i)+f'](题目卡/{i}.md) · [D{primaryday[i]}]({DAYS_FROM_BANK}/D{primaryday[i]}.md)' for i in SUPP]
    emit('专题索引.md','\n'.join(ix))

    pending=['# 材料待核清单','',f'[专题索引](专题索引.md) · [历史总任务板]({DAYS_FROM_BANK}/00_总任务板.md)','','以下题目保留原文以便回查，不计入达标扣分。待核仅表示当前材料不能可靠作标准题，不表示考点可以不学。','', '| 编号 | 题卡 | 原因 |','|---|---|---|']
    pending += [f'| {i} | [{title(i)}](题目卡/{i}.md) | {note} |' for i,note in PENDING.items()]
    pending += ['','## 已作明确整理的题干','', '下列题卡明确标示了整理/改编，原文仍可回查。','']
    pending += ['- ['+title(i)+f'](题目卡/{i}.md)' for i in REPAIRS]
    pending += ['','## 已发现的解析冲突','', '按题号到[解析索引](解析索引.md)查看核对说明。','']
    pending += ['- ['+title(i)+f'](解析索引.md#{i})' for i in CHECKS]
    emit('材料待核清单.md','\n'.join(pending))
    emit('错题复测板.md','''# 错题复测板

[返回总任务板](00_总任务板.md)

每道真实错题只建一行。D24、D26、D29和D30先按此表回收实际错题，默认题可替换。材料待核只登记“材料”，不当作能力失分。错因：概念 / 方法 / 代数 / 读题 / 时间 / 材料。

| 已关闭 | 编号及题卡链接 | 首做D | 已见/未见 | 错因 | 首个错误步骤 | 正确起手 | D+2复测 | D+7复测 |
|---|---|---|---|---|---|---|---|---|
| [ ] |  |  |  |  |  |  | [ ] D__ | [ ] D__ |

## 阶段验收

- [ ] D4：冲激、性质、卷积基础小题至少8/10。
- [ ] D10：傅里叶、滤波、采样混合小题至少8/10；会画频谱运算。
- [ ] D16：标准二阶响应与ROC题能独立完成。
- [ ] D22：差分系统、离散卷积、ROC、DTFT有独立正确样题。
- [ ] D27：混合小题目标85%，计算题能处理数据变式。
- [ ] D30：已见与未见、材料问题与能力问题分开记录。
''')
    manifest={
        'source_questions':214,'supplements':len(SUPP),'pending_questions':len(PENDING),
        'days':[dict(day=d[0],theme=d[1],file=f'{DAYS_FROM_BANK}/D{d[0]}.md',required=required[d[0]],optional=optional[d[0]]) for d in DAY_DATA],
        'questions':[dict(id=i,year=r['year'],question=r['question'],primary=r['primary'],first_day=primaryday[i],file=f'题目卡/{i}.md',pending=i in PENDING,edited=i in REPAIRS,score=r['score']) for i,r in legacy.items()],
        'supplement_ids':list(SUPP),
    }
    emit('题库索引.json',json.dumps(manifest,ensure_ascii=False,indent=2))

def index_text(name):
    if name in FILES:
        return FILES[name]
    return output_path(name).read_text(encoding='utf-8')


def append_section(name, year, body):
    text = index_text(name)
    start, end = f'<!-- paper-{year} -->', f'<!-- /paper-{year} -->'
    section = '\n'.join([start, *body, end])
    if start in text or end in text:
        if section not in text:
            raise ValueError(f'{name} 的{year}卷索引段已存在且内容不同，保留现有内容')
    else:
        text = text.rstrip('\n') + '\n\n' + section + '\n'
    FILES[name] = text


def card_score(score):
    return f'训练估分 {score:.2f} 分（老师约数）' if score is not None else '训练估分待核'


def sync_card_score(path, score):
    # 只替换题头的已有配分字段，原样保留作答、手改和换行。
    with path.open(encoding='utf-8', newline='') as stream:
        text = stream.read()
    header, divider, answer = text.partition('## 作答区')
    updated = re.sub(r'(?m)^(?:参考分|训练估分)(?: [\d.]+ 分(?:（老师约数）)?|待核)(?=\r?$)',
                     card_score(score), header, count=1)
    if updated != header:
        path.write_text(updated + divider + answer, encoding='utf-8', newline='')


def append_paper(year):
    rows = [r for r in ROWS if r['year'] == year]
    if not rows:
        raise ValueError(f'逐题编码.json 中没有{year}年记录，请先运行生成统计.py')
    ids = [key(year, r['question']) for r in rows]
    if len(set(ids)) != len(rows) or any(not re.fullmatch(r'[\w-]+', i) for i in ids):
        raise ValueError(f'{year}卷题卡编号重复或含非法路径字符')
    stems = extract_stems(rows)
    manifest = json.loads(index_text('题库索引.json'))
    indexed = {r['id']:r for r in manifest['questions']}
    for ident, item in indexed.items():
        item['score'] = BY_ID[ident]['score']
    topic_index = [f'<a id="paper-{year}"></a>', '', f'## {year} 年独立卷 · {len(rows)}题', '',
                   f'[题面](../md/{year}.md) · [逐题来源与训练估分](../复习分析/逐题考点索引.md) · [近五年高频考点分值覆盖](../复习分析/近五年高频考点分值覆盖.md)', '']
    answers = [f'<a id="paper-{year}"></a>', '', f'## {year} 年解析情况', '',
               f'[题面](../md/{year}.md) · [返回本卷题卡](专题索引.md#paper-{year})', '']
    for ident, r in zip(ids, rows):
        if r.get('answer_line') is not None:
            ANSWER_LINES.setdefault(year,{})[r['question']] = r['answer_line']
        name = f'题目卡/{ident}.md'
        score = r['score']
        card = [f'# {title(ident)}', '', f'[历史总任务板](../{DAYS_FROM_BANK}/00_总任务板.md) · [本卷题卡](../专题索引.md#paper-{year})', '',
                card_score(score), '', clean_images(stems[ident], '../../'), '',
                f"来源：[{year}年 {r['question']}，L{r['line']}]({source_link(r, folder=OUT / '题目卡')}) · 主考点：{TOPICS[r['primary']]}。", '',
                '## 作答区', '', '> 我的推导 / 图形 / 答案：', '', f'[解析情况](../解析索引.md#{ident})']
        emit(name, '\n'.join(card))
        answers.extend(answer_entry(ident))
        item = dict(id=ident, year=year, question=r['question'], primary=r['primary'], first_day=None,
                    file=name, pending=ident in PENDING, edited=ident in REPAIRS, score=score, answer_line=r.get('answer_line'))
        if ident not in indexed:
            manifest['questions'].append(item)
        elif any(indexed[ident].get(k) != v for k,v in item.items()):
            raise ValueError(f'题库索引.json 中的 {ident} 与逐题编码不符')
    for topic, label in TOPICS.items():
        items = [i for i in ids if BY_ID[i]['primary'] == topic]
        if items:
            topic_index += [f'### {topic} · {label} · {len(items)}题', '']
            topic_index.extend(f'- [{title(i)}](题目卡/{i}.md)' for i in items)
            topic_index.append('')
    supplements = ['## 2025 年补充资料', '', '[补充题面](../md/2025补充题面.md) · [补充参考答案](../md/2025补充参考答案.md)。两份资料沿用2025卷原题号。', '']
    for name in ('专题索引.md', '解析索引.md'):
        append_section(name, 2025, supplements)
    append_section('专题索引.md', year, topic_index)
    append_section('解析索引.md', year, answers)
    manifest['source_questions'] = len(manifest['questions'])
    emit('题库索引.json', json.dumps(manifest, ensure_ascii=False, indent=2))
    for name in ('00_总任务板.md', '专题索引.md', '解析索引.md'):
        folder = output_path(name).parent
        prefix = BANK_FROM_DAYS + '/' if folder == ARCHIVE else ''
        sources = relative(BASE / 'md', folder)
        navigation = (f"全库{manifest['source_questions']}道真题，其中{year}卷{len(rows)}题。"
                      f"[{year}独立卷题卡]({prefix}专题索引.md#paper-{year}) · [{year}解析情况]({prefix}解析索引.md#paper-{year}) · "
                      f'[2025补充题面]({sources}/2025补充题面.md) · [2025补充参考答案]({sources}/2025补充参考答案.md)。下列旧D1—D30目录沿用截至2025卷的统计。')
        text = index_text(name)
        if navigation not in text:
            heading, newline, body = text.partition('\n')
            FILES[name] = heading + newline + '\n' + navigation + '\n' + body


def validate(append_year=None):
    # 生成前验证所有本地链接和图片。锚点仅校验本题库内显式生成的ASCII锚点。
    links=0;images=0
    generated = {output_path(name).resolve(): text for name, text in FILES.items()}
    for name,text in FILES.items():
        base=output_path(name).parent
        targets=re.findall(r'!?\[[^\]]*\]\(([^)]+)\)',text)
        targets+=re.findall(r'src=[\"\']([^\"\']+)[\"\']',text)
        for target in targets:
            if re.match(r'https?://',target):continue
            path,_,anchor=target.partition('#')
            resolved=(base/path).resolve() if path else output_path(name).resolve()
            if resolved in generated:
                if anchor:assert f'id="{anchor}"' in generated[resolved],(name,target,'missing internal anchor')
            else:assert resolved.is_file(),(name,target,'missing target')
            links+=1
            if resolved.suffix.lower() in ['.jpg','.jpeg','.png']:images+=1
    manifest = json.loads(FILES['题库索引.json'])
    for day in manifest['days']:
        target = (OUT / day['file']).resolve()
        assert target == ARCHIVE / f"D{day['day']}.md" and (target in generated or target.is_file()), day
    items = manifest['questions']
    assert len(items) == len(BY_ID) == manifest['source_questions']
    assert {item['id'] for item in items} == set(BY_ID)
    cards = sum(p.startswith('题目卡/') for p in FILES)
    if append_year is None:
        assert cards == len(items) + len(SUPP)
        for n in range(1,31):assert f'D{n}.md' in FILES
    else:
        assert cards == sum(r['year'] == append_year for r in items)
    print(json.dumps(dict(files=len(FILES),question_cards=cards,local_links=links,image_references=images),ensure_ascii=False))

if __name__=='__main__':
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--force', action='store_true')
    mode.add_argument('--append-year', type=int, choices=[2026], help='仅新增本年题卡并追加到现有索引')
    args = parser.parse_args()
    if args.append_year is None:
        build_legacy()
        if any(r['year'] == 2026 for r in ROWS):
            append_paper(2026)
    else:
        append_paper(args.append_year)
    validate(args.append_year)
    if args.append_year is None and not args.force and any(output_path(p).exists() for p in FILES):
        raise SystemExit('题库已存在。追加2026卷请用 --append-year 2026。')
    for name, text in FILES.items():
        dest = output_path(name)
        dest.parent.mkdir(parents=True, exist_ok=True)
        if args.append_year is not None and dest.exists():
            if name.startswith('题目卡/'):
                sync_card_score(dest, BY_ID[dest.stem]['score'])
                continue
            if dest.read_text(encoding='utf-8') == text:
                continue
        dest.write_text(text, encoding='utf-8')
    print(f'题库：{OUT}；历史日程：{ARCHIVE}')
