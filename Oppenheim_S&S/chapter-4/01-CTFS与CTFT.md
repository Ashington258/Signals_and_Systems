# CTFS 与 CTFT

## 1 连续时间信号的两种表示

周期信号用傅里叶级数（CTFS）分解为离散谐波，非周期信号通常用傅里叶变换（CTFT）描述连续频谱。两者都用复指数合成信号。

| 对比项 | 周期信号的 CTFS | 非周期信号的 CTFT |
|---|---|---|
| 分析范围 | 一个周期，取平均 | 整个时间轴 |
| 频率 | $n\Omega$，$n\in\mathbb Z$ | 连续变量 $\omega$ |
| 分析结果 | 级数系数 $F_n$ | 频谱 $F(\omega)$ |
| 合成方式 | 对谐波求和 | 对频率积分 |

## 2 周期信号的 CTFS

对于周期为 $T$ 的信号，有
$$
f(t+T)=f(t)
$$
定义基频和基波角频率
$$
f_0=\frac{1}{T},\qquad
\Omega=\frac{2\pi}{T}
$$

周期信号可以分解为一组复指数的加权和。由于每个分量都要满足 $e^{j\omega(t+T)}=e^{j\omega t}$，所以 $\omega T=2\pi n$，只需用到 $\omega=n\Omega$ 这些离散频率。

### 三角函数形式

$$
\boxed{
f(t)=\frac{a_0}{2}
+\sum_{n=1}^{\infty}
\left[
a_n\cos(n\Omega t)
+b_n\sin(n\Omega t)
\right]
}
$$
其中，傅里叶系数为
$$
a_n=\frac{2}{T}
\int_{-T/2}^{T/2}
f(t)\cos(n\Omega t)\,dt
$$
$$
b_n=\frac{2}{T}
\int_{-T/2}^{T/2}
f(t)\sin(n\Omega t)\,dt
$$

### 复指数形式

利用欧拉公式
$$
e^{j\theta}=\cos\theta+j\sin\theta
$$
可以将傅里叶级数写成更加简洁的形式：
$$
\boxed{
f(t)=\sum_{n=-\infty}^{+\infty}
F_n e^{jn\Omega t}
}
$$
其中
$$
\boxed{
F_n=\frac{1}{T}
\int_{-T/2}^{T/2}
f(t)e^{-jn\Omega t}\,dt
}
$$
复数系数 $F_n$ 同时包含了振幅和相位信息。

分析时，乘以 $e^{-jn\Omega t}$ 会把第 $n$ 次谐波移到零频。其余谐波在一个周期内的平均值都为零，因此取平均就能单独提取系数 $F_n$。特别地，$F_{0}$ 是信号的直流分量。

## 3 非周期信号的 CTFT

傅里叶变换用连续的角频率变量 $\omega$ 描述信号。对绝对可积的 $f(t)$，正变换由下式第一行定义。在通常的反演条件下，第二行给出逆变换。

$$
\begin{aligned}
\text{分析}\quad F(\omega)&=\int_{-\infty}^{\infty}f(t)e^{-j\omega t}\,dt,\\
\text{合成}\quad f(t)&=\frac1{2\pi}\int_{-\infty}^{\infty}F(\omega)e^{j\omega t}\,d\omega.
\end{aligned}
$$

对普通连续频谱，宽度为 $d\omega$ 的微小频段在合成时贡献约 $\frac{1}{2\pi}F(\omega)e^{j\omega t}\,d\omega$。这说明级数按谐波**求和**，逆变换按频率**积分**。

周期信号也可以做广义傅里叶变换，得到冲激频谱。计算时可查[变换性质与常用变换对](./02-CTFT的性质与常用变换对.md)，推导和例题见[CTFS 与 CTFT 的关系](./03-CTFS与CTFT的关系.md)。

## 附表　傅里叶分析方法对照

| 简称 | 英文全称 | 中文全称 | 典型时域对象 | 频域形态 |
|---|---|---|---|---|
| **CTFS**（FS） | Continuous-Time Fourier Series | 连续时间傅里叶级数 | 连续时间、**周期**信号 | 离散谐波线谱 |
| **CTFT**（FT） | Continuous-Time Fourier Transform | 连续时间傅里叶变换 | 连续时间、**非周期**信号 | 通常为连续谱 |
| **DTFS**（DFS） | Discrete-Time Fourier Series | 离散时间傅里叶级数 | 离散时间、**周期**序列 | 离散、**周期**（以 $N$ 为周期） |
| **DTFT** | Discrete-Time Fourier Transform | 离散时间傅里叶变换 | 离散时间、**非周期**序列 | 连续时间、**周期**（以 $2\pi$ 为周期） |
| **DFT**(工程实现) | Discrete Fourier Transform | 离散傅里叶变换 | 离散、**有限长**序列（$N$ 点） | 离散、**有限长**频谱（$N$ 点，可周期延拓） |
