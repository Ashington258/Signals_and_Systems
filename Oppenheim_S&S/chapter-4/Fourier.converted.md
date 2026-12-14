---
author:
- name: Ashington
  affilnum: 1
affiliation:
- num: 1
  name: Wuhan Textile University
  email: Ashington258@proton.me
date: '2026-12-13'
---
# 连续时间傅里叶变换

## 定义与存在条件

采用角频率 $\omega$（rad/s），简记 $F(\omega)=F(j\omega)$。与[拉普拉斯变换](../chapter-9/Laplace.md)对照：当双边拉普拉斯变换的 ROC 包含虚轴时，令 $s=j\omega$ 即得傅里叶变换。

| 形式 | 定义 |
| --- | --- |
| **正变换** | $F(\omega)=\displaystyle\int_{-\infty}^{\infty}f(t)e^{-j\omega t}\,dt$ |
| **逆变换** | $f(t)=\dfrac{1}{2\pi}\displaystyle\int_{-\infty}^{\infty}F(\omega)e^{j\omega t}\,d\omega$ |

$\int_{-\infty}^{\infty}\lvert f(t)\rvert\,dt<\infty$ 是正变换作为普通积分存在的充分条件。常数、正弦、周期信号等采用广义傅里叶变换，频域冲激的系数表示该谱线的**权重**。

## 常用双边变换对

记 $u(t)$ 为单位阶跃，$\delta(t)$ 为单位冲激。沿用华师 838 真题参考解析的门函数记号 $G_\tau(t)$：下标 $\tau>0$ 表示**全宽**，中心在原点，高为 1。即 $\lvert t\rvert<\tau/2$ 时取 1，$\lvert t\rvert>\tau/2$ 时取 0。频域同理，$G_{2W}(\omega)$ 的左右边界是 $-W$ 和 $W$。端点取值不影响变换积分。[2021 二-2 解析](../../databese/华中师范838/md/2021.md#L196) · [2020 一-3 解析](../../databese/华中师范838/md/2020.md#L99)

| 时域 $f(t)$ | 频域 $F(\omega)$ | 核对 |
| --- | --- | --- |
| $\delta(t-t_0)$ | $e^{-j\omega t_0}$ | $t_0=0$ 时得到 1 |
| $1$ | $2\pi\delta(\omega)$ | 直流谱线在原点 |
| $e^{j\omega_0t}$ | $2\pi\delta(\omega-\omega_0)$ | 谱线在 $+\omega_0$ |
| $\cos(\omega_0t)$ | $\pi[\delta(\omega-\omega_0)+\delta(\omega+\omega_0)]$ | 实偶，两根同号 |
| $\sin(\omega_0t)$ | $\dfrac{\pi}{j}[\delta(\omega-\omega_0)-\delta(\omega+\omega_0)]$ | 纯虚奇，正频率权重为 $-j\pi$（$\omega_0>0$） |
| $e^{-at}u(t)$，$a>0$ | $\dfrac{1}{a+j\omega}$ | $F(0)=1/a$ |
| $e^{-a\lvert t\rvert}$，$a>0$ | $\dfrac{2a}{a^2+\omega^2}$ | 实偶，$F(0)=2/a$ |
| $G_\tau(t)$ | $\dfrac{2\sin(\omega\tau/2)}{\omega}$ | $F(0)=\tau$，等于脉冲面积 |
| $\dfrac{\sin(Wt)}{\pi t}$，$W>0$ | $G_{2W}(\omega)$ | 截止角频率为 $W$，$f(0)=W/\pi$ |
| $u(t)$ | $\pi\delta(\omega)+\operatorname{pv}\dfrac{1}{j\omega}$ | 常数分量 $1/2$ 对应第一项；$\operatorname{pv}$ 表示柯西主值 |

## 常用性质

统一记号：$f(t)\leftrightarrow F(\omega)$，$g(t)\leftrightarrow G(\omega)$。同一行的左右两式互为变换对。

### 时频对偶

$$
\boxed{f(t)\longleftrightarrow F(\omega)\quad\Longrightarrow\quad F(t)\longleftrightarrow 2\pi f(-\omega)}
$$

把频谱表达式 $F$ 当作时域信号再做一次正变换，得到原信号的反转，并乘以 $2\pi$。

### 微分—乘法对偶

$$
\boxed{\begin{array}{c}
\text{时间微分}\ \leftrightarrow\ \text{频域乘法}\\[3pt]
\begin{array}{ccc}
f(t)&\longleftrightarrow&F(\omega)\\
\big\downarrow{\scriptstyle d/dt}&&\big\downarrow{\scriptstyle\times\,j\omega}\\
f'(t)&\longleftrightarrow&j\omega F(\omega)
\end{array}\\[5pt]
f^{(n)}(t)\longleftrightarrow(j\omega)^n F(\omega)
\end{array}}
\qquad
\boxed{\begin{array}{c}
\text{乘 }t\ \leftrightarrow\ \text{频域微分}\\[3pt]
\begin{array}{ccc}
f(t)&\longleftrightarrow&F(\omega)\\
\big\downarrow{\scriptstyle\times\,t}&&\big\downarrow{\scriptstyle j\,d/d\omega}\\
tf(t)&\longleftrightarrow&j\dfrac{dF}{d\omega}
\end{array}\\[5pt]
t^nf(t)\longleftrightarrow j^n\dfrac{d^nF}{d\omega^n}
\end{array}}
$$

时间积分可写成 $u*f$。例如 $f$ 绝对可积且有有限的一阶绝对矩时，由阶跃变换对得到

$$
\boxed{\begin{array}{ccc}
f(t)&\longleftrightarrow&F(\omega)\\
\big\downarrow{\scriptstyle\int_{-\infty}^t(\cdot)\,d\tau}&&\big\downarrow{\scriptstyle\times\,\mathcal F\{u\}}\\
\displaystyle\int_{-\infty}^{t} f(\tau)\,d\tau&\longleftrightarrow&
F(\omega)\operatorname{pv}\dfrac{1}{j\omega}+\pi F(0)\delta(\omega)
\end{array}}
$$

### 时移—频移对偶

$$
\boxed{\begin{array}{c}
\text{时间延迟}\ \leftrightarrow\ \text{乘相位因子}\\[3pt]
\begin{array}{ccc}
f(t)&\longleftrightarrow&F(\omega)\\
\big\downarrow{\scriptstyle t\mapsto t-t_0}&&\big\downarrow{\scriptstyle\times\,e^{-j\omega t_0}}\\
f(t-t_0)&\longleftrightarrow&e^{-j\omega t_0}F(\omega)
\end{array}\end{array}}
\qquad
\boxed{\begin{array}{c}
\text{乘复指数}\ \leftrightarrow\ \text{频谱搬移}\\[3pt]
\begin{array}{ccc}
f(t)&\longleftrightarrow&F(\omega)\\
\big\downarrow{\scriptstyle\times\,e^{j\omega_0t}}&&\big\downarrow{\scriptstyle\omega\mapsto\omega-\omega_0}\\
e^{j\omega_0t}f(t)&\longleftrightarrow&F(\omega-\omega_0)
\end{array}\end{array}}
$$

乘余弦时，先拆成两个复指数：$f(t)\cos(\omega_0t)\leftrightarrow\tfrac12[F(\omega-\omega_0)+F(\omega+\omega_0)]$。

### 卷积—乘法对偶

$$
\boxed{\begin{array}{c}
\text{时间卷积}\ \leftrightarrow\ \text{频域乘法}\\[3pt]
\begin{array}{ccc}
f,g&\longleftrightarrow&F,G\\
\big\downarrow{\scriptstyle *_t}&&\big\downarrow{\scriptstyle\times}\\
(f*g)(t)&\longleftrightarrow&F(\omega)G(\omega)
\end{array}\end{array}}
\qquad
\boxed{\begin{array}{c}
\text{时间乘法}\ \leftrightarrow\ \text{频域卷积}\\[3pt]
\begin{array}{ccc}
f,g&\longleftrightarrow&F,G\\
\big\downarrow{\scriptstyle\times}&&\big\downarrow{\scriptstyle *_\omega/(2\pi)}\\
f(t)g(t)&\longleftrightarrow&\dfrac{1}{2\pi}(F*G)(\omega)
\end{array}\end{array}}
$$

两个卷积均对全轴积分，例如 $(F*G)(\omega)=\int_{-\infty}^{\infty}F(\nu)G(\omega-\nu)\,d\nu$。频域卷积外的 $1/(2\pi)$ 来自逆变换约定。

### 尺度变换

$$
\boxed{\begin{array}{ccc}
f(t)&\longleftrightarrow&F(\omega)\\
\big\downarrow{\scriptstyle t\mapsto at}&&\big\downarrow{\scriptstyle\omega\mapsto\omega/a,\;\times\,1/\lvert a\rvert}\\
f(at)&\longleftrightarrow&\dfrac{1}{\lvert a\rvert}F\!\left(\dfrac{\omega}{a}\right),\quad a\ne0
\end{array}}
$$

取 $a=-1$ 得时间反转 $f(-t)\leftrightarrow F(-\omega)$。结合共轭性质 $f^*(t)\leftrightarrow F^*(-\omega)$，可知实信号满足 $F(-\omega)=F^*(\omega)$；实偶信号的谱实偶，实奇信号的谱纯虚奇。

## 周期信号：从单周期波形到冲激谱

设 $f_T(t)$ 的周期为 $T_1$，$\omega_1=2\pi/T_1$。在原时间轴上截取一个完整周期，其余处置零，得 $f_0(t)$。记单周期片段的变换为 $F_0(\omega)$，周期信号的复指数级数系数为 $F_n$。

$$
\boxed{
f_T(t)\xrightarrow{\text{截取一周期}}f_0(t)
\xrightarrow{\mathcal F}F_0(\omega)
\xrightarrow{\omega=n\omega_1,\;\div T_1}F_n
}
$$

| 题目所求 | 写到哪一步 |
| --- | --- |
| **级数系数** | $F_n=\dfrac{1}{T_1}\displaystyle\int_{b}^{b+T_1} f_T(t)e^{-jn\omega_1t}\,dt=\dfrac{1}{T_1}F_0(n\omega_1)$，$n\in\mathbb Z$ |
| **级数表示** | $f_T(t)=\displaystyle\sum_{n=-\infty}^{\infty}F_n e^{jn\omega_1t}$ |
| **傅里叶变换** | $F_T(\omega)=2\pi\displaystyle\sum_{n=-\infty}^{\infty}F_n\delta(\omega-n\omega_1)$ |

给有限个正弦或复指数时，直接展开读 $F_n$；给周期重复的矩形或三角脉冲时，用已知的单脉冲变换取样；给一般分段波形时，直接在一个周期内积分。若已知 $F_T(\omega)$，将第 $n$ 根冲激的权重除以 $2\pi$ 即得 $F_n$。

**真题核对**　周期单位冲激串在以零为中心的一个周期内只有 $\delta(t)$，故 $F_0(\omega)=1$，所有 $F_n=1/T_1$。题目若接着问变换，每根谱线权重为 $2\pi/T_1$。[2012 一-3](../../databese/华中师范838/专题题库/题目卡/2012-1-3.md)
