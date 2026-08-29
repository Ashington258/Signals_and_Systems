# LTI 微分方程的初始跃变

## 例1

某 LTI 系统满足

$$
y''(t)+2y'(t)+y(t)=f''(t)+2f(t),
$$

已知 $y(0^-)=1$、$y'(0^-)=-1$、$f(t)=u(t)$，求 $y(0^+)$ 和 $y'(0^+)$。

### 直接设奇异部分

由 \(f(t)=u(t)\) 得
\[
f''(t)+2f(t)=\delta'(t)+2u(t),
\]
所以右端的奇异部分为 \(\delta'(t)\)。记
\[
[y]_0:=y(0^+)-y(0^-),\qquad [y']_0:=y'(0^+)-y'(0^-).
\]
根据分布求导公式，
\[
(Dy)_{\mathrm{sing}}=[y]_0\delta(t),\qquad
(D^2y)_{\mathrm{sing}}=[y']_0\delta(t)+[y]_0\delta'(t).
\]
由于 \(y\) 项本身不产生冲激项，故
\[
\bigl[(D^2+2D+1)y\bigr]_{\mathrm{sing}}
=[y]_0\delta'(t)+\bigl([y']_0+2[y]_0\bigr)\delta(t).
\]
与右端比较 \(\delta'(t)\) 和 \(\delta(t)\) 的系数：
\[
[y]_0=1,\qquad [y']_0+2[y]_0=0
\quad\Longrightarrow\quad [y']_0=-2.
\]
因此
\[
\boxed{y(0^+)=y(0^-)+[y]_0=2,\qquad
y'(0^+)=y'(0^-)+[y']_0=-3}.
\]

### 严谨解答(包含正则部分)

方程变为

$$
(D^2+2D+1)y(t) = \delta'(t) + 2u(t)
$$
由 $f(t)=u(t)$ 可知 $f''(t)=\delta'(t)$，所以方程右端的奇异部分为 $\delta'(t)$。记

$$
[y]_0=y(0^+)-y(0^-),\qquad [y']_0=y'(0^+)-y'(0^-).
$$

根据分布求导公式，

$$
y'=\{y'\}+[y]_0\delta(t),\qquad
y''=\{y''\}+[y']_0\delta(t)+[y]_0\delta'(t).
$$

因此，方程左端的奇异部分为

$$
[y]_0\delta'(t)+\bigl([y']_0+2[y]_0\bigr)\delta(t).
$$

与右端的 $\delta'(t)$ 比较 $\delta'(t)$ 和 $\delta(t)$ 的系数，得到

$$
[y]_0=1,\qquad [y']_0+2[y]_0=0
\quad\Longrightarrow\quad [y']_0=-2.
$$

故

$$
y(0^+)=1+[y]_0=2,\qquad
y'(0^+)=-1+[y']_0=-3.
$$

最终结果为

$$
\boxed{y(0^+)=2,\qquad y'(0^+)=-3}.
$$

## 例2

**已知激励信号为**

$$
e(t)=e^{-t}u(t),
$$

**零状态响应为**
$$
r(t)=\left(\frac{1}{2}e^{-t}-e^{-2t}+2e^{-3t}\right)u(t).
$$

**（1）若已知**

$$
r(0^-)=1,\qquad r'(0^-)=2.
$$

**（2）若已知**

$$
r(0^+)=1,\qquad r'(0^+)=2.
$$

分别求 $y_{zi},y$(零输入和全响应)
