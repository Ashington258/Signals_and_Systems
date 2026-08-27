from pathlib import Path

import schemdraw
import schemdraw.dsp as dsp
import schemdraw.elements as elm


OUTPUT_DIR = Path(__file__).parent.parent / "assets"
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


def add_bounds(drawing):
    drawing.add(elm.Line().at((-2.4, -1.9)).to((-2.4, 1.9)).color("none"))
    drawing.add(elm.Line().at((9.0, -1.9)).to((9.0, 1.9)).color("none"))


def method_one():
    drawing = schemdraw.Drawing(show=False)
    input_branch = (-1.0, 0.0)
    sum_input = (1.0, 0.0)
    integrator = (3.2, 0.0)
    sum_output = (5.4, 0.0)
    output_branch = (7.2, 0.0)

    drawing.add(dsp.Circle().at(sum_input).label(r"$\Sigma$", fontsize=15))
    drawing.add(dsp.Square().at(integrator).label(r"$\frac{1}{s}$"))
    drawing.add(dsp.Circle().at(sum_output).label(r"$\Sigma$", fontsize=15))
    add_bounds(drawing)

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


def method_two():
    drawing = schemdraw.Drawing(show=False)
    input_branch = (-1.0, 0.0)
    sum_state = (1.0, 0.0)
    integrator = (3.2, 0.0)
    state_branch = (4.8, 0.0)
    sum_output = (7.0, 0.0)

    drawing.add(dsp.Circle().at(sum_state).label(r"$\Sigma$", fontsize=15))
    drawing.add(dsp.Square().at(integrator).label(r"$\frac{1}{s}$"))
    drawing.add(dsp.Circle().at(sum_output).label(r"$\Sigma$", fontsize=15))
    add_bounds(drawing)

    wire(drawing, [(-2.2, 0.0), sum_state])
    wire(drawing, [(2.0, 0.0), integrator])
    wire(drawing, [(4.2, 0.0), sum_output])
    wire(drawing, [(8.0, 0.0), (8.8, 0.0)])

    drawing.add(elm.Dot(radius=0.07).at(input_branch))
    drawing.add(elm.Dot(radius=0.07).at(state_branch))
    label(drawing, r"$e(t)$", (-1.65, 0.13))
    label(drawing, r"$q(t)$", (4.8, 0.28))
    label(drawing, r"$b_0-a_0b_1$", (5.9, -0.13), valign="top")
    label(drawing, r"$r(t)$", (8.4, 0.13))
    label(drawing, r"$+$", (1.18, 0.2), valign="center", fontsize=10)
    label(drawing, r"$+$", (1.5, 0.3), valign="center", fontsize=10)
    label(drawing, r"$+$", (7.18, 0.2), valign="center", fontsize=10)
    label(drawing, r"$+$", (7.5, -0.3), valign="center", fontsize=10)

    wire(drawing, [input_branch, (-1.0, -1.5), (7.5, -1.5), (7.5, -0.5)])
    label(drawing, r"$b_1$", (3.0, -1.37))
    wire(drawing, [state_branch, (4.8, 1.5), (1.5, 1.5), (1.5, 0.5)])
    label(drawing, r"$-a_0$", (3.15, 1.63))
    return drawing


def save(drawing, stem):
    for extension in ("svg", "pdf", "png"):
        drawing.save(OUTPUT_DIR / f"{stem}.{extension}", transparent=True, dpi=240)


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    schemdraw.config(font="Times New Roman", fontsize=FONT_SIZE, lw=LINE_WIDTH)
    save(method_one(), "intermediate_variable_method_1")
    save(method_two(), "intermediate_variable_method_2")


if __name__ == "__main__":
    main()