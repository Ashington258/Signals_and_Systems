# Z 变换的性质与常用变换对

## 定义与收敛域

令 $z=re^{j\omega}$，$r>0$。双边 Z 变换就是对 $x[n]r^{-n}$ 作离散时间傅里叶变换（DTFT）。与[拉普拉斯变换](../chapter-9/Laplace.md)和[连续时间傅里叶变换](../chapter-4/02-CTFT的性质与常用变换对.md)对照，连续时间在 $s$ 平面取虚轴，离散时间在 $z$ 平面取单位圆。

| 形式 | 定义 |
| --- | --- |
| **双边** | $X(z)=\displaystyle\sum_{n=-\infty}^{\infty}x[n]z^{-n}$ |
| **单边** | $X_+(z)=\displaystyle\sum_{n=0}^{\infty}x[n]z^{-n}$，含 $x[0]$ |
| **双边逆变换** | $x[n]=\dfrac{1}{2\pi j}\displaystyle\oint_C X(z)z^{n-1}\,dz$，$C$ 为 ROC 内绕原点逆时针一周的圆 |

**收敛域（ROC）** 由 $\sum_{n=-\infty}^{\infty}\lvert x[n]\rvert r^{-n}<\infty$ 确定。若 ROC 包含单位圆，令 $r=1$ 即得 $X(e^{j\omega})=\sum_{n=-\infty}^{\infty}x[n]e^{-j\omega n}$。

对有理 $X(z)$，ROC 不含极点。右边序列取最外层极点圆之外，左边序列取最内层极点圆之内，双边序列取相邻极点圆之间。$z=0$ 和 $z=\infty$ 是否包含，另看序列中是否有正、负下标的非零项。

## 常用双边变换对

记 $u[n]$ 为单位阶跃，$u[0]=1$，$\delta[n]$ 为单位样值。下表中 $r=\lvert z\rvert$，$a\ne0$，$0<\omega_0<\pi$，$N\ge2$ 为整数。ROC 栏先列有限 $z$ 的范围。

| 时域 $x[n]$ | $z$ 域 $X(z)$ | ROC |
| --- | --- | --- |
| $\delta[n]$ | $1$ | 全平面 |
| $\delta[n-k]$，$k\in\mathbb Z$ | $z^{-k}$ | $k>0$ 时除去原点，$k\le0$ 时全平面 |
| $u[n]$ | $\dfrac{1}{1-z^{-1}}$ | $r>1$ |
| $u[n]-u[n-N]$ | $\dfrac{1-z^{-N}}{1-z^{-1}}$，$X(1)=N$ | $r>0$ |
| $a^n u[n]$ | $\dfrac{1}{1-az^{-1}}=\dfrac{z}{z-a}$ | $r>\lvert a\rvert$ |
| $-a^n u[-n-1]$ | $\dfrac{1}{1-az^{-1}}=\dfrac{z}{z-a}$ | $r<\lvert a\rvert$ |
| $na^n u[n]$ | $\dfrac{az^{-1}}{(1-az^{-1})^2}$ | $r>\lvert a\rvert$ |
| $(n+1)a^n u[n]$ | $\dfrac{1}{(1-az^{-1})^2}$ | $r>\lvert a\rvert$ |
| $a^n\cos(\omega_0 n)u[n]$ | $\dfrac{1-a\cos(\omega_0)z^{-1}}{1-2a\cos(\omega_0)z^{-1}+a^2z^{-2}}$ | $r>\lvert a\rvert$ |
| $a^n\sin(\omega_0 n)u[n]$ | $\dfrac{a\sin(\omega_0)z^{-1}}{1-2a\cos(\omega_0)z^{-1}+a^2z^{-2}}$ | $r>\lvert a\rvert$ |
| $a^{\lvert n\rvert}$，$0<\lvert a\rvert<1$ | $\dfrac{1-a^2}{(1-az^{-1})(1-az)}$ | $\lvert a\rvert<r<1/\lvert a\rvert$ |

**同一代数式，按 ROC 选展开方向。** 以一阶极点为例，$z^{-n}$ 的系数就是 $x[n]$。

$$
\boxed{\frac{z}{z-a}=\begin{cases}
1+az^{-1}+a^2z^{-2}+\cdots,&\lvert z\rvert>\lvert a\rvert,\\[4pt]
- a^{-1}z-a^{-2}z^2-\cdots,&\lvert z\rvert<\lvert a\rvert.
\end{cases}}
$$

第二行没有常数项，故 $x[0]=0$，左边序列写成 $-a^n u[-n-1]$。若分子为 $1$，先写成 $\dfrac{1}{z-a}=z^{-1}\dfrac{z}{z-a}$，再将对应序列右移一位。

## 常用性质

以下默认双边变换，记 $x[n]\leftrightarrow X(z)$，$y[n]\leftrightarrow Y(z)$。线性组合 $Ax[n]+By[n]\leftrightarrow AX(z)+BY(z)$。原 ROC 有公共部分时，和与时域卷积的 ROC 至少包含该部分，极零相消后可能扩大。

### 差分—乘法与乘序号—微分

$$
\boxed{\begin{array}{c}
\text{一阶后向差分}\ \leftrightarrow\ \text{乘 }1-z^{-1}\\[3pt]
\begin{array}{ccc}
x[n]&\longleftrightarrow&X(z)\\
\big\downarrow{\scriptstyle\nabla}&&\big\downarrow{\scriptstyle\times\,(1-z^{-1})}\\
x[n]-x[n-1]&\longleftrightarrow&(1-z^{-1})X(z)
\end{array}\\[5pt]
\nabla^k x[n]\longleftrightarrow(1-z^{-1})^k X(z)
\end{array}}
\qquad
\boxed{\begin{array}{c}
\text{乘 }n\ \leftrightarrow\ z\text{ 域微分}\\[3pt]
\begin{array}{ccc}
x[n]&\longleftrightarrow&X(z)\\
\big\downarrow{\scriptstyle\times\,n}&&\big\downarrow{\scriptstyle -z\,d/dz}\\
nx[n]&\longleftrightarrow&-z\dfrac{dX}{dz}
\end{array}\\[5pt]
n^k x[n]\longleftrightarrow\left(-z\dfrac{d}{dz}\right)^k X(z)
\end{array}}
$$

累加可写成 $x*u$。当 $X(z)$ 的 ROC 与 $\lvert z\rvert>1$ 有公共部分时，得到

$$
\boxed{\begin{array}{ccc}
x[n]&\longleftrightarrow&X(z)\\
\big\downarrow{\scriptstyle *\,u[n]}&&\big\downarrow{\scriptstyle\div\,(1-z^{-1})}\\
\displaystyle\sum_{k=-\infty}^{n}x[k]&\longleftrightarrow&\dfrac{X(z)}{1-z^{-1}}
\end{array}}
$$

### 时移—指数加权

$$
\boxed{\begin{array}{c}
\text{时间延迟}\ \leftrightarrow\ \text{乘 }z^{-k}\\[3pt]
\begin{array}{ccc}
x[n]&\longleftrightarrow&X(z)\\
\big\downarrow{\scriptstyle n\mapsto n-k}&&\big\downarrow{\scriptstyle\times\,z^{-k}}\\
x[n-k]&\longleftrightarrow&z^{-k}X(z)
\end{array}\end{array}}
\qquad
\boxed{\begin{array}{c}
\text{乘 }a^n\ \leftrightarrow\ z\text{ 域缩放与旋转}\\[3pt]
\begin{array}{ccc}
x[n]&\longleftrightarrow&X(z)\\
\big\downarrow{\scriptstyle\times\,a^n}&&\big\downarrow{\scriptstyle z\mapsto z/a}\\
a^nx[n]&\longleftrightarrow&X(z/a)
\end{array}\end{array}}
$$

时移只可能改变 $0$ 和 $\infty$ 的归属。乘 $a^n$ 后，ROC 的内外半径均乘 $\lvert a\rvert$。取 $a=e^{j\omega_0}$，在单位圆上即得频移 $X(e^{j(\omega-\omega_0)})$。

### 卷积—乘法对偶

$$
\boxed{\begin{array}{c}
\text{时间卷积}\ \leftrightarrow\ z\text{ 域乘法}\\[3pt]
\begin{array}{ccc}
x,y&\longleftrightarrow&X,Y\\
\big\downarrow{\scriptstyle *_n}&&\big\downarrow{\scriptstyle\times}\\
(x*y)[n]&\longleftrightarrow&X(z)Y(z)
\end{array}\\[5pt]
(x*y)[n]=\displaystyle\sum_{k=-\infty}^{\infty}x[k]y[n-k]
\end{array}}
\qquad
\boxed{\begin{array}{c}
\text{时间乘法}\ \leftrightarrow\ z\text{ 域围线卷积}\\[3pt]
\begin{array}{ccc}
x,y&\longleftrightarrow&X,Y\\
\big\downarrow{\scriptstyle\times}&&\big\downarrow{\scriptstyle *_z}\\
x[n]y[n]&\longleftrightarrow&\displaystyle\frac{1}{2\pi j}\oint_C X(v)Y(z/v)\frac{dv}{v}
\end{array}\end{array}}
$$

右式取以原点为圆心的逆时针圆周 $C$，使沿途的 $v$ 在 $X$ 的 ROC 内，$z/v$ 在 $Y$ 的 ROC 内。

### 时间反转与共轭

$$
\boxed{x[-n]\longleftrightarrow X(z^{-1})}
\qquad
\boxed{x^*[n]\longleftrightarrow X^*(z^*)}
$$

时间反转使 $r_1<\lvert z\rvert<r_2$ 变为 $1/r_2<\lvert z\rvert<1/r_1$。例如 $a^nu[n]$ 反转后为 $a^{-n}u[-n]$，仍保留 $n=0$ 这一项。

## 单边 Z 变换与初始条件

### 延迟与超前

单边求和从 $n=0$ 开始。延迟一位时首项变成 $x[-1]$，超前一位时原来的 $x[0]$ 被移出求和范围。

| 时域 | 单边 Z 变换 |
| --- | --- |
| $x[n-1]$ | $z^{-1}X_+(z)+x[-1]$ |
| $x[n-2]$ | $z^{-2}X_+(z)+z^{-1}x[-1]+x[-2]$ |
| $x[n+1]$ | $z[X_+(z)-x[0]]$ |
| $x[n+2]$ | $z^2[X_+(z)-x[0]]-zx[1]$ |

例如 $y[n]-ay[n-1]=x[n]$（$n\ge0$），已知 $y[-1]=b$。代入延迟公式得

$$
Y_+(z)-a\big[z^{-1}Y_+(z)+b\big]=X_+(z)
\quad\Longrightarrow\quad
\boxed{Y_+(z)=\underbrace{\frac{ab}{1-az^{-1}}}_{\text{零输入}}+\underbrace{\frac{X_+(z)}{1-az^{-1}}}_{\text{零状态}}}.
$$

令 $z\to\infty$ 得 $y[0]=ab+x[0]$，与原方程取 $n=0$ 一致。

### 初值定理与终值定理

$$
\boxed{\begin{aligned}
\text{初值定理}\quad x[0]&=\lim_{z\to\infty}X_+(z)\\[5pt]
\text{终值定理}\quad \lim_{n\to\infty}x[n]&=\lim_{z\to1}(1-z^{-1})X_+(z)
\end{aligned}}
$$

对有理 $X_+(z)$，用终值定理前先检查 $(1-z^{-1})X_+(z)$ 约分后的所有极点是否都在单位圆内。例如 $(-1)^n u[n]$ 在 $z=-1$ 处仍有极点，序列持续振荡，终值不存在。
