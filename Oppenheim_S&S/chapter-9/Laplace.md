# 拉普拉斯变换

## 定义与收敛域

令 $s=\sigma+j\omega$。双边拉普拉斯变换就是对 $f(t)e^{-\sigma t}$ 作傅里叶变换。

| 形式 | 定义 |
| --- | --- |
| **双边** | $F(s)=\displaystyle\int_{-\infty}^{\infty}f(t)e^{-st}\,dt$ |
| **单边** | $F_+(s)=\displaystyle\int_{0^-}^{\infty}f(t)e^{-st}\,dt$，含 $t=0$ 处的冲激 |

**收敛域（ROC）** 是使变换积分绝对收敛的所有 $s$ 的集合。双边变换要把 $F(s)$ 和 ROC 一起给出，才能唯一确定时域信号。

## 常用双边变换对

记 $u(t)$ 为单位阶跃，$\delta(t)$ 为单位冲激，$a,t_0\in\mathbb R$，$\omega_0>0$。

| 时域 $f(t)$ | $s$ 域 $F(s)$ | ROC（$\sigma=\operatorname{Re}s$） |
| --- | --- | --- |
| $\delta(t)$ | $1$ | 全平面 |
| $\delta(t-t_0)$ | $e^{-st_0}$ | 全平面 |
| $u(t)$ | $\dfrac{1}{s}$ | $\sigma>0$ |
| $e^{at}u(t)$ | $\dfrac{1}{s-a}$ | $\sigma>a$ |
| $-e^{at}u(-t)$ | $\dfrac{1}{s-a}$ | $\sigma<a$ |
| $t^n e^{at}u(t)$，$n=0,1,2,\ldots$ | $\dfrac{n!}{(s-a)^{n+1}}$ | $\sigma>a$ |
| $\cos(\omega_0 t)u(t)$ | $\dfrac{s}{s^2+\omega_0^2}$ | $\sigma>0$ |
| $\sin(\omega_0 t)u(t)$ | $\dfrac{\omega_0}{s^2+\omega_0^2}$ | $\sigma>0$ |
| $e^{-a\lvert t\rvert}$，$a>0$ | $\dfrac{2a}{a^2-s^2}$ | $-a<\sigma<a$ |

## 常用性质

统一记号：\(f(t)\leftrightarrow F(s)\)、\(g(t)\leftrightarrow G(s)\)、\(\mathsf{B}_0=f(0^-)\)，\(t_0\ge 0\)。

### 微分—乘法对偶

$$
\boxed{
\begin{array}{c}
\text{时间微分}\ \leftrightarrow\ s\text{域乘法}\\[3pt]
\begin{array}{ccc}
f(t)&\longleftrightarrow&F(s)\\
\big\downarrow{\scriptstyle \mathsf{D}_t}
&&
\big\downarrow{\scriptstyle s(\cdot)-\mathsf{B}_0}\\
f'(t)&\longleftrightarrow&sF(s)-f(0^-)
\end{array}\\[5pt]
f^{(n)}(t)\longleftrightarrow
s^nF(s)-\displaystyle\sum_{k=0}^{n-1}s^{n-1-k}f^{(k)}(0^-)
\end{array}
}
\qquad
\boxed{
\begin{array}{c}
\text{乘 }t\ \leftrightarrow\ s\text{域微分}\\[3pt]
\begin{array}{ccc}
f(t)&\longleftrightarrow&F(s)\\
\big\downarrow{\scriptstyle \times\,t}
&&
\big\downarrow{\scriptstyle-\mathsf{D}_s}\\
tf(t)&\longleftrightarrow&-\dfrac{dF}{ds}
\end{array}\\[5pt]
t^nf(t)\longleftrightarrow
(-1)^n\dfrac{d^nF}{ds^n}
\end{array}
}
$$

$$
\boxed{
\begin{array}{ccc}
f(t)&\longleftrightarrow&F(s)\\
\big\downarrow{\scriptstyle \displaystyle\int_{0^-}^{t}(\cdot)\,d\tau}
&&
\big\downarrow{\scriptstyle \div\,s}\\
\displaystyle\int_{0^-}^{t}f(\tau)\,d\tau
&\longleftrightarrow&
\dfrac{F(s)}{s}
\end{array}
}
$$

### 初值定理与终值定理

$$
\boxed{
\begin{aligned}
\text{初值定理}\quad f(0^+) &= \lim_{s\to+\infty}sF_+(s) \\[5pt]
\text{终值定理}\quad f(\infty) &= \lim_{s\to0^+}sF_+(s)
\end{aligned}
}
$$

### 时移—指数对偶

$$
\boxed{
\begin{array}{c}
\text{时间延迟}\ \leftrightarrow\ \text{乘 }e^{-st_0}\\[3pt]
\begin{array}{ccc}
f(t)&\longleftrightarrow&F(s)\\
\big\downarrow{\scriptstyle \mathsf{T}_{t_0}}
&&
\big\downarrow{\scriptstyle\times\,e^{-st_0}}\\
f(t-t_0)u(t-t_0)
&\longleftrightarrow&
e^{-st_0}F(s)
\end{array}
\end{array}
}
\qquad
\boxed{
\begin{array}{c}
\text{乘 }e^{s_0t}\ \leftrightarrow\ s\text{域平移}\\[3pt]
\begin{array}{ccc}
f(t)&\longleftrightarrow&F(s)\\
\big\downarrow{\scriptstyle\times\,e^{s_0t}}
&&
\big\downarrow{\scriptstyle s\mapsto s-s_0}\\
e^{s_0t}f(t)
&\longleftrightarrow&
F(s-s_0)
\end{array}
\end{array}
}
$$

### 卷积—乘法对偶

$$
\boxed{
\begin{array}{c}
\text{时间卷积}\ \leftrightarrow\ s\text{域乘法}\\[3pt]
\begin{array}{ccc}
f,g&\longleftrightarrow&F,G\\
\big\downarrow{\scriptstyle *_t}
&&
\big\downarrow{\scriptstyle\times}\\
(f*g)(t)&\longleftrightarrow&F(s)G(s)
\end{array}\\[5pt]
(f*g)(t)=\displaystyle\int_0^t f(\tau)g(t-\tau)\,d\tau
\end{array}
}
\qquad
\boxed{
\begin{array}{c}
\text{时间乘法}\ \leftrightarrow\ s\text{域卷积}\\[3pt]
\begin{array}{ccc}
f,g&\longleftrightarrow&F,G\\
\big\downarrow{\scriptstyle\times}
&&
\big\downarrow{\scriptstyle *_s}\\
f(t)g(t)
&\longleftrightarrow&
\displaystyle\frac{1}{2\pi j}
\int_{c-j\infty}^{c+j\infty}
F(\sigma)G(s-\sigma)\,d\sigma
\end{array}
\end{array}
}
$$

### 尺度变换

$$
\boxed{
\begin{array}{ccc}
f(t)&\longleftrightarrow&F(s)\\
\big\downarrow{\scriptstyle t\mapsto at}
&&
\big\downarrow{\scriptstyle
\displaystyle \frac{1}{a}\,F\left(\frac{s}{a}\right)}\\
f(at)&\longleftrightarrow&
\displaystyle\frac{1}{a}F\left(\frac{s}{a}\right),
\qquad a>0
\end{array}
}
$$

$$
\boxed{
\text{双边变换中：}\qquad
f(at)\longleftrightarrow
\frac{1}{|a|}F\left(\frac{s}{a}\right),
\qquad a\ne 0
}
$$
