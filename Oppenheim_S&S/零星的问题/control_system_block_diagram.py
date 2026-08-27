from pathlib import Path

import schemdraw
import schemdraw.dsp as dsp
import schemdraw.elements as elm


OUTPUT_STEM = Path(__file__).parent.parent / "assets" / Path(__file__).stem
LINE_WIDTH = 1.45
FONT_SIZE = 13


def wire(drawing, points, *, arrow=True):
    for start, end in zip(points, points[1:]):
        element = elm.Arrow if arrow and end == points[-1] else elm.Line
        segment = element().at(start).to(end).linewidth(LINE_WIDTH)
        drawing.add(segment)


def label(
    drawing,
    text,
    position,
    *,
    halign="center",
    valign="bottom",
    fontsize=FONT_SIZE,
):
    drawing.add(
        elm.Label()
        .at(position)
        .label(text, fontsize=fontsize, halign=halign, valign=valign)
    )


def build_diagram():
    schemdraw.config(font="Times New Roman", fontsize=FONT_SIZE, lw=LINE_WIDTH)
    drawing = schemdraw.Drawing(show=False)

    sum_left = (0.0, 0.0)
    integrator_1 = (2.7, 0.0)
    integrator_2 = (6.0, 0.0)
    sum_right = (11.2, 0.0)

    drawing.add(dsp.Circle().at(sum_left).label(r"$\Sigma$", fontsize=15))
    drawing.add(dsp.Square().at(integrator_1).label(r"$\frac{1}{s}$"))
    drawing.add(dsp.Square().at(integrator_2).label(r"$\frac{1}{s}$"))
    drawing.add(dsp.Circle().at(sum_right).label(r"$\Sigma$", fontsize=15))

    wire(drawing, [(-1.8, 0.0), (0.0, 0.0)])
    wire(drawing, [(1.0, 0.0), (2.7, 0.0)])
    wire(drawing, [(3.7, 0.0), (6.0, 0.0)])
    wire(drawing, [(7.0, 0.0), (8.0, 0.0)], arrow=False)
    wire(drawing, [(12.2, 0.0), (13.6, 0.0)])

    label(drawing, r"$f(t)$", (-1.08, 0.12))
    label(drawing, r"$x''(t)$", (1.85, 0.12))
    label(drawing, r"$x'(t)$", (4.85, 0.12))
    label(drawing, r"$x(t)$", (7.5, 0.12))
    label(drawing, r"$y(t)$", (12.9, 0.12))

    label(drawing, r"$+$", (0.18, 0.2), valign="center", fontsize=10)
    label(drawing, r"$-$", (0.35, -0.3), valign="center", fontsize=10)
    label(drawing, r"$-$", (0.65, -0.3), valign="center", fontsize=10)

    xddot_branch = (1.85, 0.0)
    xprime_branch = (4.85, 0.0)
    x_branch = (7.5, 0.0)
    for point in (xddot_branch, xprime_branch, x_branch):
        drawing.add(elm.Dot(radius=0.07).at(point))

    wire(drawing, [xddot_branch, (1.85, 2.0), (11.7, 2.0), (11.7, 0.5)])
    label(drawing, r"$b_2$", (10.0, 2.12))

    wire(drawing, [xprime_branch, (4.85, 1.25), (10.6, 1.25), (10.6, 0.0), (11.2, 0.0)])
    label(drawing, r"$b_1$", (9.5, 1.37))

    wire(drawing, [(8.0, 0.0), (9.9, 0.0), (9.9, -0.85), (11.7, -0.85), (11.7, -0.5)])
    label(drawing, r"$b_0$", (10.7, -0.73), valign="top")

    wire(drawing, [xprime_branch, (4.85, -1.25), (0.35, -1.25), (0.35, -0.5)])
    label(drawing, r"$a_1$", (1.3, -1.13), valign="top")

    wire(drawing, [x_branch, (7.5, -2.0), (0.65, -2.0), (0.65, -0.5)])
    label(drawing, r"$a_0$", (1.6, -1.88), valign="top")

    return drawing


def main():
    OUTPUT_STEM.parent.mkdir(parents=True, exist_ok=True)
    drawing = build_diagram()
    for extension in ("svg", "pdf", "png"):
        drawing.save(f"{OUTPUT_STEM}.{extension}", transparent=True, dpi=240)


if __name__ == "__main__":
    main()