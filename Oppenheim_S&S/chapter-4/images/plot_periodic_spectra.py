"""Regenerate the two SVG figures for 01a with NumPy and Matplotlib."""
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np

BLUE, ORANGE, GREEN, INK = '#00558B', '#D55E00', '#007354', '#202932'
STYLE = {
    'font.family': 'DejaVu Sans', 'mathtext.fontset': 'dejavusans',
    'font.size': 8.5, 'legend.fontsize': 8, 'legend.frameon': False,
    'axes.spines.top': False, 'axes.spines.right': False, 'axes.linewidth': .65,
    'axes.edgecolor': INK, 'axes.labelcolor': INK, 'text.color': INK,
    'xtick.color': INK, 'ytick.color': INK, 'xtick.major.size': 3,
    'ytick.major.size': 3, 'svg.fonttype': 'path', 'svg.hashsalt': 'ctfs',
    'savefig.facecolor': 'white', 'savefig.bbox': None,
}


def panels(count, height):
    fig, axes = plt.subplots(count, figsize=(178 / 25.4, height / 25.4))
    fig.subplots_adjust(left=.115, right=.968, top=.95, bottom=12 / height, hspace=.57)
    for ax, letter in zip(axes, 'ABC'):
        ax.text(-.112, 1.01, letter, transform=ax.transAxes, weight='bold', fontsize=10)
        ax.axhline(0, color='#79818a', lw=.6, zorder=0)
    return fig, axes


def pulses(ax):
    for k in range(-2, 3):
        t = 5 * k + np.array([-2.5, -.5, -.5, .5, .5, 2.5])
        ax.plot(t, [0, 0, 1, 1, 0, 0], color=INK, lw=1.35)
    ax.set(xlim=(-11, 11), ylim=(-.08, 1.38), xticks=np.arange(-10, 11, 5),
           yticks=[0, 1], xlabel=r'$t$ (s)', ylabel=r'$f_T(t)$')
    for start, end, y, label in [(0, 5, 1.18, r'$T=5\ \mathrm{s}$'),
                                  (-.5, .5, .55, r'$\tau=1\ \mathrm{s}$')]:
        ax.annotate('', (end, y), (start, y), arrowprops=dict(
            arrowstyle='<->', shrinkA=0, shrinkB=0, color=INK, lw=.8))
        x = (start + end) / 2 if y > 1 else 1.7
        ax.text(x, y, label, ha='center', va='center', bbox=dict(fc='white', ec='none', pad=1))


def spectrum(ax, period, impulses=False):
    omega = 2 * np.pi / period
    n = np.arange(-3 * period, 3 * period + 1)
    x = n * omega
    samples = np.sinc(n / period)
    ticks = np.arange(-6, 7, 2)
    ax.set_xticks(ticks * np.pi, [rf'${k}\pi$' if k else '0' for k in ticks])
    ax.set(xlim=(-6.2 * np.pi, 6.2 * np.pi), xlabel=r'$\omega$ (rad/s)')
    if impulses:
        weights = omega * samples
        for pos, w in zip(x, weights):
            if abs(w) < 1e-12:
                continue
            ax.annotate('', (pos, w), (pos, 0), arrowprops=dict(
                arrowstyle='-|>', shrinkA=0, shrinkB=0, mutation_scale=min(9, 62 * abs(w)),
                lw=1.1, color=GREEN))
        ax.set(ylim=(-.35 * omega, 1.2 * omega), ylabel=r'$2\pi F_n$')
        ax.set_yticks([0, omega/2, omega], ['0', r'$\pi/5$', r'$2\pi/5$'])
        ax.text(.035, .8, r'$2\pi F_n = \Omega F_0(n\Omega)$', transform=ax.transAxes)
    else:
        w = np.linspace(-6.2 * np.pi, 6.2 * np.pi, 1601)
        ax.plot(w, np.sinc(w / (2 * np.pi)), '--', color=ORANGE, lw=1.45, label=r'$F_0(\omega)$')
        ax.vlines(x, 0, samples, color=BLUE, lw=.85)
        ax.plot(x, samples, 'o', color=BLUE, ms=4, mew=.45, mec='white', label=r'$F_0(n\Omega)=T F_n$')
        ax.set(ylim=(-.35, 1.2), yticks=[0, .5, 1], ylabel=r'$F_0(\omega)$ (s)')
        ax.legend(loc='upper left', handlelength=2.6)
        step = r'\pi' if period == 2 else r'2\pi/5'
        ax.text(.965, .82, rf'$T={period}\ \mathrm{{s}}$' + '\n' + rf'$\Omega={step}\ \mathrm{{rad/s}}$',
                transform=ax.transAxes, ha='right', va='top', linespacing=1.5)


def save(fig, name):
    fig.savefig(Path(__file__).with_name(name + '.svg'), metadata={'Date': None})
    plt.close(fig)


if __name__ == '__main__':
    with mpl.rc_context(STYLE):
        fig, axes = panels(3, 144)
        pulses(axes[0])
        spectrum(axes[1], 5)
        spectrum(axes[2], 5, impulses=True)
        save(fig, '时域周期化与频域采样')
        fig, axes = panels(2, 102)
        for axis, period in zip(axes, (2, 5)):
            spectrum(axis, period)
        save(fig, '重复周期与谱线间隔')
