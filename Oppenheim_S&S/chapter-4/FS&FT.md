# FS和FT 以及他们的关系

| 简称 | 英文全称 | 中文全称 | 时域对象 | 频域形态 |
|---|---|---|---|---|
| **CTFS**（FS） | Continuous-Time Fourier Series | 连续时间傅里叶级数 | 连续、**周期**信号 | 离散、**非周期**（谐波线谱） |
| **CTFT**（FT） | Continuous-Time Fourier Transform | 连续时间傅里叶变换 | 连续、**非周期**信号 | 连续、**非周期** |
| **DTFS**（DFS） | Discrete-Time Fourier Series | 离散时间傅里叶级数 | 离散、**周期**序列 | 离散、**周期**（以 \(N\) 为周期） |
| **DTFT** | Discrete-Time Fourier Transform | 离散时间傅里叶变换 | 离散、**非周期**序列 | 连续、**周期**（以 \(2\pi\) 为周期） |
| **DFT**(工程实现) | Discrete Fourier Transform | 离散傅里叶变换 | 离散、**有限长**序列（\(N\) 点） | 离散、**有限长**频谱（\(N\) 点，可周期延拓） |

本笔记主要介绍 FS 和 FT 以及他们的关系
## 1 FS 连续时间傅里叶级数

1. 基本思想
对于周期为 \(T\) 的信号，有
\[
x(t+T)=x(t)
\]
定义基频和基波角频率
\[
f_0=\frac{1}{T},\qquad
\omega_0=\frac{2\pi}{T}
\]
傅里叶级数可以将这个周期信号分解为直流分量、基波以及各次谐波的叠加。
2. 三角函数形式
\[
\boxed{
x(t)=\frac{a_0}{2}
+\sum_{n=1}^{\infty}
\left[
a_n\cos(n\omega_0t)
+b_n\sin(n\omega_0t)
\right]
}
\]
其中，傅里叶系数为
\[
a_n=\frac{2}{T}
\int_{-T/2}^{T/2}
x(t)\cos(n\omega_0t)\,dt
\]
\[
b_n=\frac{2}{T}
\int_{-T/2}^{T/2}
x(t)\sin(n\omega_0t)\,dt
\]

3. 复指数形式
利用欧拉公式
\[
e^{i\theta}=\cos\theta+i\sin\theta
\]
可以将傅里叶级数写成更加简洁的形式：
\[
\boxed{
x(t)=\sum_{n=-\infty}^{+\infty}
c_ne^{in\omega_0t}
}
\]
其中
\[
\boxed{
c_n=\frac{1}{T}
\int_{-T/2}^{T/2}
x(t)e^{-in\omega_0t}\,dt
}
\]
复数系数 \(c_n\) 同时包含了振幅和相位信息。

这种形式非常重要，因为它是从傅里叶级数过渡到傅里叶变换的基础。

## 2 FT 连续时间傅里叶变换

采用角频率 \(\omega\) 表示，正变换为
\[
\boxed{
X(\omega)=
\int_{-\infty}^{+\infty}
x(t)e^{-i\omega t}\,dt
}
\]
它将时域信号转换为频域表示。

对应的逆变换为
\[
\boxed{
x(t)=\frac{1}{2\pi}
\int_{-\infty}^{+\infty}
X(\omega)e^{i\omega t}\,d\omega
}
\]

## 3 二者的关系


### 1 从傅里叶级数推导傅里叶变换

将非周期信号 \(x(t)\) 在区间 \([-T/2,T/2]\) 内截取并进行周期延拓，得到周期信号 \(x_T(t)\)。令基波角频率 \(\omega_0=\Delta\omega=\frac{2\pi}{T}\)，各次谐波角频率 \(\omega_n=n\Delta\omega\)，定义截断信号的频谱 \(X_T(\omega)\)，则由复指数傅里叶级数可得

\[
\begin{aligned}
X_T(\omega)
&=\int_{-T/2}^{T/2}x(t)e^{-j\omega t}\,dt\\[4pt]
c_n
&=\frac{1}{T}\int_{-T/2}^{T/2}x(t)e^{-jn\omega_0t}\,dt\\
&=\frac{1}{T}X_T(n\omega_0)
=\frac{\Delta\omega}{2\pi}X_T(\omega_n)\\[4pt]
x_T(t)
&=\sum_{n=-\infty}^{\infty}c_ne^{jn\omega_0t}\\
&=\frac{1}{2\pi}\sum_{n=-\infty}^{\infty}
X_T(\omega_n)e^{j\omega_nt}\Delta\omega
\end{aligned}
\]

当 \(T\to\infty\) 时，\(x_T(t)\to x(t)\)，\(X_T(\omega)\to X(\omega)\)，且 \(\Delta\omega=\frac{2\pi}{T}\to0\)，离散频率趋于连续，在适当的收敛条件下，根据黎曼积分的定义，求和转化为积分，从而得到傅里叶变换对

\[
\boxed{
\begin{aligned}
X(\omega)&=\int_{-\infty}^{\infty}x(t)e^{-j\omega t}\,dt
&&\text{（正变换）}\\[6pt]
x(t)&=\frac{1}{2\pi}\int_{-\infty}^{\infty}
X(\omega)e^{j\omega t}\,d\omega
&&\text{（逆变换）}
\end{aligned}
}
\]

**结论：傅里叶变换是傅里叶级数在周期趋于无穷大时的极限形式。**

\[
\underbrace{\text{周期信号、离散频谱、求和}}_{\text{傅里叶级数（CTFS）}}
\xrightarrow[\Delta\omega\to0]{T\to\infty}
\underbrace{\text{非周期信号、连续频谱、积分}}_{\text{傅里叶变换（CTFT）}}
\]

### 2 周期信号的傅里叶变换

上一节让周期趋于无穷大，这里固定周期 $T$，求周期信号的广义傅里叶变换。两种方法统一用 $\Omega=2\pi/T$ 表示基波角频率（即前文的 $\omega_0$），用 $F_n$ 表示复指数级数系数（即前文的 $c_n$）。

| 时域信号 | 对应的傅里叶变换 |
|---|---|
| $f_0(t)$，截取一个周期、其余位置补零 | $F_0(\omega)$，连续频谱 |
| $f_T(t)$，周期为 $T$ 的原信号 | $F_T(\omega)$，冲激频谱 |

求周期信号的 CTFT，只需确定**谱线的位置和每根冲激的权重**。

1. **定位置**。算出 $\Omega=2\pi/T$，谱线只可能出现在 $\omega=n\Omega$，其中 $n\in\mathbb Z$。
2. **截一周期**。任选完整区间 $[t_0,t_0+T)$，区间内保留 $f_T(t)$，区间外置零，得到 $f_0(t)$。保留原时间坐标，若平移波形要计入相位。
3. **求权重**。用基本变换对和变换性质求 $F_0(\omega)$，在 $n\Omega$ 处取样，乘以 $\Omega$ 即得冲激权重。采样值为零时，该处没有谱线。

$$
\boxed{F_T(\omega)=\sum_{n\in\mathbb Z}
\underbrace{\Omega F_0(n\Omega)}_{\text{冲激权重}}
\underbrace{\delta(\omega-n\Omega)}_{\text{谱线位置}}}
$$

#### 方法一　傅里叶级数法

**同时求 CTFS 和 CTFT，或已知谐波分解时用。** 若能直接读出复指数系数 $F_n$，可跳过截取和积分。每个复指数对应一根冲激，权重为系数的 $2\pi$ 倍。

$$
\boxed{
\begin{aligned}
f_T(t)
&\xrightarrow{\text{截取一个周期}} f_0(t)
\xrightarrow{\text{基本变换对（背诵）}} F_0(\omega)\\[6pt]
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

#### 方法二　冲激串周期化法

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

#### 对照两条链路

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

两种方法的完整推导见[周期信号的傅里叶](./周期信号的傅里叶.md)。

#### 例题　用方法一求周期门信号的傅里叶变换

**题目**　将幅度为 $1$、宽度为 $\tau$、中心在原点的门信号 $G_\tau(t)$ 以周期 $T$ 重复，其中 $0<\tau<T$。求周期信号 $f_T(t)$ 的傅里叶变换 $F_T(\omega)$。

$$
G_\tau(t)=\begin{cases}
1,& |t|<\tau/2,\\
0,& \text{其他},
\end{cases}
\qquad f_T(t)=\sum_{k\in\mathbb Z}G_\tau(t-kT),
\qquad \Omega=\frac{2\pi}{T}.
$$

**解题链路**

$$
f_T(t)\xrightarrow{\text{截取一个周期}}f_0(t)=G_\tau(t)
\xrightarrow{\text{门信号变换对}}F_0(\omega)
\xrightarrow{\text{谐波处取样，除以 }T}F_n
\xrightarrow{\text{逐项变换}}F_T(\omega).
$$

**第一步　截取一个周期，写出单个门的频谱。** 选 $[-T/2,T/2)$，恰好包含一个完整的门，且中心在原点，无须引入时移相位。由[门信号变换对](../速查/信号与系统公式性质速查.md)得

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

