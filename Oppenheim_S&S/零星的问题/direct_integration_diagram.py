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
        drawing.add(element().at(start).to(end).linewidth(LINE_WIDTH))


def label(drawing, text, position, *, valign="bottom", fontsize=FONT_SIZE):
    drawing.add(
        elm.Label()
        .at(position)
        .label(text, fontsize=fontsize, halign="center", valign=valign)
    )


def build_diagram():
    schemdraw.config(font="Times New Roman", fontsize=FONT_SIZE, lw=LINE_WIDTH)
    drawing = schemdraw.Drawing(show=False)

    input_branch = (-1.0, 0.0)
    sum_input = (1.0, 0.0)
    integrator = (3.2, 0.0)
    sum_output = (5.4, 0.0)
    output_branch = (7.2, 0.0)

    drawing.add(dsp.Circle().at(sum_input).label(r"$\Sigma$", fontsize=15))
    drawing.add(dsp.Square().at(integrator).label(r"$\frac{1}{s}$"))
    drawing.add(dsp.Circle().at(sum_output).label(r"$\Sigma$", fontsize=15))
    drawing.add(elm.Line().at((-2.4, -1.9)).to((-2.4, 1.9)).color("none"))
    drawing.add(elm.Line().at((8.6, -1.9)).to((8.6, 1.9)).color("none"))

    wire(drawing, [(-2.2, 0.0), sum_input])
    wire(drawing, [(2.0, 0.0), integrator])
    wire(drawing, [(4.2, 0.0), sum_output])
    wire(drawing, [(6.4, 0.0), (8.4, 0.0)])

    drawing.add(elm.Dot(radius=0.07).at(input_branch))
    drawing.add(elm.Dot(radius=0.07).at(output_branch))

    label(drawing, r"$e(t)$", (-1.65, 0.13))
    label(drawing, r"$b_0$", (0.0, 0.13))
    label(drawing, r"$x(t)$", (4.8, 0.13))
    label(drawing, r"$r(t)$", (7.85, 0.13))
    label(drawing, r"$+$", (1.18, 0.2), valign="center", fontsize=10)
    label(drawing, r"$+$", (1.5, 0.3), valign="center", fontsize=10)
    label(drawing, r"$+$", (5.58, 0.2), valign="center", fontsize=10)
    label(drawing, r"$+$", (5.9, -0.3), valign="center", fontsize=10)

    wire(drawing, [input_branch, (-1.0, -1.5), (5.9, -1.5), (5.9, -0.5)])
    label(drawing, r"$b_1$", (2.5, -1.37))

    wire(drawing, [output_branch, (7.2, 1.5), (1.5, 1.5), (1.5, 0.5)])
    label(drawing, r"$-a_0$", (4.35, 1.63))

    return drawing


def main():
    OUTPUT_STEM.parent.mkdir(parents=True, exist_ok=True)
    drawing = build_diagram()
    for extension in ("svg", "pdf", "png"):
        drawing.save(f"{OUTPUT_STEM}.{extension}", transparent=True, dpi=240)


if __name__ == "__main__":
    main()