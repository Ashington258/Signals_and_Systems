# CTFS 与 CTFT 的关系

从[CTFS 的复指数形式](./01-CTFS与CTFT.md)出发，先看周期趋于无穷大时，求和如何变成积分。再固定周期，求周期信号的冲激频谱。

## 1 周期趋于无穷大时，从级数到积分

将非周期信号 $f(t)$ 在区间 $[-T/2,T/2]$ 内截取并进行周期延拓，得到周期信号 $f_T(t)$。令基波角频率 $\Omega=\Delta\omega=\frac{2\pi}{T}$，各次谐波角频率 $\omega_n=n\Delta\omega$，记截取后、延拓前的信号频谱为 $F_0(\omega)$，则由复指数傅里叶级数可得

$$
\begin{aligned}
F_0(\omega)
&=\int_{-T/2}^{T/2}f(t)e^{-j\omega t}\,dt\\[4pt]
F_n
&=\frac{1}{T}\int_{-T/2}^{T/2}f(t)e^{-jn\Omega t}\,dt\\
&=\frac{1}{T}F_0(n\Omega)
=\frac{\Delta\omega}{2\pi}F_0(\omega_n)\\[4pt]
f_T(t)
&=\sum_{n=-\infty}^{\infty}F_n e^{jn\Omega t}\\
&=\frac{1}{2\pi}\sum_{n=-\infty}^{\infty}
F_0(\omega_n)e^{j\omega_nt}\Delta\omega
\end{aligned}
$$

当 $T\to\infty$ 时，$f_T(t)\to f(t)$，$F_0(\omega)\to F(\omega)$，且 $\Delta\omega=\frac{2\pi}{T}\to0$，离散频率趋于连续，在适当的收敛条件下，根据黎曼积分的定义，求和转化为积分，从而得到傅里叶变换对

$$
\boxed{
\begin{aligned}
F(\omega)&=\int_{-\infty}^{\infty}f(t)e^{-j\omega t}\,dt
&&\text{（正变换）}\\[6pt]
f(t)&=\frac{1}{2\pi}\int_{-\infty}^{\infty}
F(\omega)e^{j\omega t}\,d\omega
&&\text{（逆变换）}
\end{aligned}
}
$$

## 2 固定周期时，时域周期化对应频域采样

**把一个波形每隔 $T$ 秒重复一次，就在它的连续频谱上每隔 $\Omega=2\pi/T$ 取一个样。** 每个采样值乘以 $\Omega$，就是周期信号的 CTFT 在该处的冲激权重。

| 时域信号 | 对应的傅里叶变换 |
|---|---|
| $f_0(t)$，截取一个周期、其余位置补零 | $F_0(\omega)$，连续频谱 |
| $f_T(t)$，周期为 $T$ 的原信号 | $F_T(\omega)$，冲激频谱 |

### 从采样值到 CTFS 系数，再到 CTFT 冲激权重

$$
f_T(t)=\sum_{n=-\infty}^{\infty}F_n e^{jn\Omega t},
\qquad \boxed{F_n=\frac{1}{T}F_0(n\Omega)}.
$$

非零周期信号的普通傅里叶积分通常不收敛。在广义函数意义下，对级数逐项作 CTFT 得

$$
\sum_{n=-\infty}^{\infty} F_n e^{jn\Omega t}
\xleftrightarrow{\mathcal F}
2\pi\sum_{n=-\infty}^{\infty} F_n\,\delta(\omega-n\Omega).
$$

以图中零频处为例，蓝点读数是 $F_0(0)=1$，除以 $T$ 得直流系数 $F_{n=0}=1/5$，再乘 $2\pi$ 得零频冲激权重 $2\pi/5$。

**为什么冲激权重要乘 $2\pi$？** 将 $A_n\delta(\omega-n\Omega)$ 代入逆变换，利用冲激的筛选性质得到

$$
\frac1{2\pi}\int_{-\infty}^{\infty} A_n\delta(\omega-n\Omega)e^{j\omega t}\,d\omega
=\frac{A_n}{2\pi}e^{jn\Omega t}.
$$

与级数中的 $F_n e^{jn\Omega t}$ 对照可知，**第 $n$ 根冲激的权重为 $A_n=2\pi F_n$**。因子 $2\pi$ 来自逆变换前的 $1/(2\pi)$。

例如，$\cos(\Omega t)=\tfrac12 e^{j\Omega t}+\tfrac12 e^{-j\Omega t}$，所以 $F_{1}=F_{-1}=1/2$，其余系数为零。对应的傅里叶变换为

$$
F_T(\omega)=\pi\delta(\omega-\Omega)+\pi\delta(\omega+\Omega).
$$

### 特例　周期冲激串

把图中的单个矩形脉冲换成单位冲激 $\delta(t)$，单个冲激的频谱恒为 $1$。每个采样值都相同，所以 $F_n=1/T$，每根冲激的权重都为 $2\pi/T=\Omega$。

$$
\boxed{
\sum_{k\in\mathbb Z}\delta(t-kT)
\xleftrightarrow{\mathcal F}
\Omega\sum_{n\in\mathbb Z}\delta(\omega-n\Omega)
}
$$

## 3 周期信号的两种求法

给有限个正弦或复指数时，直接展开读 $F_n$；给周期重复的矩形或三角脉冲时，用已知的单脉冲变换取样；给一般分段波形时，直接在一个周期内积分。若已知 $F_T(\omega)$，将第 $n$ 根冲激的权重除以 $2\pi$ 即得 $F_n$。

截取 $f_0(t)$ 时任选一个完整周期 $[t_0,t_0+T)$，保留原时间坐标，若平移波形要计入相位。

### 方法一　单周期截取法（先求级数系数）

**同时求 CTFS 和 CTFT，或已知谐波分解时用。** 若能直接读出复指数系数 $F_n$，可跳过截取和积分。每个复指数对应一根冲激，权重为系数的 $2\pi$ 倍。

$$
\boxed{
\begin{aligned}
f_T(t)
&\xrightarrow{\text{截取一个周期}} f_0(t)
\xrightarrow{\text{基本变换对}} F_0(\omega)\\[6pt]
&\xrightarrow{\omega=n\Omega\,\text{处取样，再除以 }T}
F_n=\frac{1}{T}F_0(n\Omega)\\[6pt]
&\xrightarrow{\text{对级数逐项作 CTFT}}
F_T(\omega)=2\pi\sum_{n\in\mathbb Z}F_n\,\delta(\omega-n\Omega).
\end{aligned}}
$$

**为什么取样后要除以 $T$？** 因为 $f_0(t)$ 在截取区间外为零，级数系数中的单周期积分正好等于 $F_0(\omega)$ 在 $\omega=n\Omega$ 处的值，系数定义中的平均因子 $1/T$ 仍须保留。

$$
F_n=\frac1T\int_{t_0}^{t_0+T}f_T(t)e^{-jn\Omega t}\,dt
=\frac1T\underbrace{\int_{-\infty}^{\infty}f_0(t)e^{-jn\Omega t}\,dt}_{F_0(n\Omega)}.
$$

**最后一步为什么乘 $2\pi$？** 把级数 $f_T(t)=\sum_{n\in\mathbb Z}F_n e^{jn\Omega t}$ 中的每一项按下式变换，再求和。

$$
F_n e^{jn\Omega t}\xleftrightarrow{\mathcal F}2\pi F_n\,\delta(\omega-n\Omega).
$$

### 方法二　冲激串周期化法

**题目给出单个脉冲及重复周期，只求 CTFT 时用。** 时域与冲激串卷积，每隔 $T$ 复制一次波形。频域与冲激串相乘，只保留谐波频率处的取值。

$$
\boxed{
\begin{aligned}
f_T(t)&\xrightarrow{\text{截取一个周期}} f_0(t)
\xrightarrow{\text{与冲激串卷积}} f_T(t)=f_0(t)*\operatorname{III}_T(t)\\[6pt]
&\xrightarrow{\text{卷积定理}}
F_T(\omega)=F_0(\omega)\cdot\Omega\sum_{n\in\mathbb Z}\delta(\omega-n\Omega)\\[6pt]
&\xrightarrow{\text{冲激筛选}}
F_T(\omega)=\Omega\sum_{n\in\mathbb Z}F_0(n\Omega)\,\delta(\omega-n\Omega).
\end{aligned}}
$$

**为什么截取后又要周期化？** 这样就能把原信号写成两个已知变换的信号的卷积。每个冲激平移一次波形，所有副本叠加后恢复原信号。

$$
f_0(t)*\operatorname{III}_T(t)
=\sum_{k\in\mathbb Z}f_0(t-kT)=f_T(t).
$$

**卷积定理这一步用到两组变换对**，其中冲激串的频域间隔和冲激权重都等于 $\Omega=2\pi/T$。

$$
\begin{aligned}
f_0(t)&\xleftrightarrow{\mathcal F} F_0(\omega),\\
\operatorname{III}_T(t)=\sum_{k\in\mathbb Z}\delta(t-kT)
&\xleftrightarrow{\mathcal F}\Omega\sum_{n\in\mathbb Z}\delta(\omega-n\Omega).
\end{aligned}
$$

最后利用冲激筛选性质，把每一项中的 $F_0(\omega)$ 换成对应的采样值，冲激本身保留。

$$
F_0(\omega)\delta(\omega-n\Omega)=F_0(n\Omega)\delta(\omega-n\Omega).
$$

### 两种方法的对照

两种方法可以统一到下图中。横向是傅里叶变换，纵向左侧是时域周期化，右侧是频域采样。

$$
\boxed{
\begin{array}{ccc}
f_0(t)&\xleftrightarrow{\mathcal F}&F_0(\omega)\\[6pt]
\downarrow\ {\scriptstyle *\operatorname{III}_T(t)}
&&
\downarrow\ {\scriptstyle \times\,\Omega\operatorname{III}_{\Omega}(\omega)}
\\[6pt]
f_T(t)&\xleftrightarrow{\mathcal F}&F_T(\omega)
\end{array}
}
$$

其中 $\operatorname{III}_{\Omega}(\omega)=\sum_{n\in\mathbb Z}\delta(\omega-n\Omega)$。沿右侧向下读，$F_0(\omega)$ 在各谐波处的采样值乘以 $\Omega$，就得到对应的冲激权重。

**两种方法的联系**是同一根冲激的权重满足 $2\pi F_n=\Omega F_0(n\Omega)$。因此，求级数系数时将采样值乘 $1/T$，直接求冲激权重时乘 $2\pi/T$。

**自检**时取 $n=0$。$F_0(0)$ 是单周期积分，$F_0(0)/T$ 是周期平均值，零频冲激权重应等于周期平均值的 $2\pi$ 倍。

**示例**　以周期单位冲激串为例，它在以零为中心的一个周期内只有 $\delta(t)$，故 $F_0(\omega)=1$，所有 $F_n=1/T$；改用冲激权重表示时，每根谱线权重为 $2\pi/T$。

## 4 例题　用单周期截取法求周期门信号的 CTFT

**题目**　将幅度为 $1$、宽度为 $\tau$、中心在原点的门信号 $G_\tau(t)$ 以周期 $T$ 重复，其中 $0<\tau<T$。求周期信号 $f_T(t)$ 的傅里叶变换 $F_T(\omega)$。

$$
G_\tau(t)=\begin{cases}
1,& |t|<\tau/2,\\
0,& \text{其他},
\end{cases}
\qquad f_T(t)=\sum_{k\in\mathbb Z}G_\tau(t-kT),
\qquad \Omega=\frac{2\pi}{T}.
$$

**第一步　截取一个周期，写出单个门的频谱。** 选 $[-T/2,T/2)$，恰好包含一个完整的门，且中心在原点，无须引入时移相位。由[门信号变换对](./02-CTFT的性质与常用变换对.md)得

$$
f_0(t)=G_\tau(t)\xleftrightarrow{\mathcal F}
F_0(\omega)=\tau\operatorname{Sa}\!\left(\frac{\omega\tau}{2}\right),
\qquad \operatorname{Sa}(u)=\frac{\sin u}{u},\quad \operatorname{Sa}(0)=1.
$$

**第二步　在 $\omega=n\Omega$ 处取样，求傅里叶级数系数。**

$$
\begin{aligned}
F_n&=\frac{1}{T}F_0(n\Omega)\\[4pt]
&=\frac{\tau}{T}\operatorname{Sa}\!\left(\frac{n\Omega\tau}{2}\right)
=\boxed{\frac{\tau}{T}\operatorname{Sa}\!\left(\frac{n\pi\tau}{T}\right)}.
\end{aligned}
$$

**第三步　对傅里叶级数逐项变换，写出冲激频谱。**

$$
f_T(t)=\sum_{n\in\mathbb Z}F_n e^{jn\Omega t}
\xleftrightarrow{\mathcal F}
F_T(\omega)=2\pi\sum_{n\in\mathbb Z}F_n\,\delta(\omega-n\Omega).
$$

代入第二步的 $F_n$，得到

$$
\boxed{
F_T(\omega)=\frac{2\pi\tau}{T}\sum_{n\in\mathbb Z}
\operatorname{Sa}\!\left(\frac{n\pi\tau}{T}\right)
\delta(\omega-n\Omega)
}.
$$

**自检与读谱**　取 $n=0$，直流系数为 $\tau/T$，恰好等于单位幅度门信号的占空比，零频冲激权重为 $2\pi\tau/T$。若 $\tau=T/2$，则 $F_n=\tfrac12\operatorname{Sa}(n\pi/2)$。此时所有非零偶次谐波都落在 $\operatorname{Sa}$ 的零点上，频谱只剩直流和奇次谐波。

## 5 周期化与理想采样

| 时域运算 | 频域结果 |
|---|---|
| 周期化：$f_0*\operatorname{III}_T$ | 离散线谱，权重为 $(2\pi/T)F_0(n\Omega)$ |
| 理想采样：$f_0\operatorname{III}_T$（采样点处取值明确） | 频谱按 $\Omega$ 周期复制，得到 $\frac1T\sum_{n\in\mathbb Z}F_0(\omega-n\Omega)$ |
