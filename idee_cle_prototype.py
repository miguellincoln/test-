import numpy as np
from manim import *

ZONE_A = np.array([-2.5, 0.0, 0.0])
ZONE_B = np.array([4.2, 0.0, 0.0])
CHRONO_Y = -3.4
SCALE = 0.75

SPECS = [
    {"label": "c₀", "speed": 0, "coefficient": 0.8 + 0.4j, "color": YELLOW},
    {"label": "c₁", "speed": 1, "coefficient": 1.4 * np.exp(0.2j), "color": BLUE},
    {"label": "c₋₁", "speed": -1, "coefficient": 0.6 * np.exp(1.1j), "color": GREEN},
    {"label": "c₂", "speed": 2, "coefficient": 0.4 * np.exp(2.0j), "color": PURPLE},
    {"label": "c₃", "speed": 3, "coefficient": 0.5 * np.exp(2.8j), "color": RED},
]


def vector_at(spec, t, speed=None):
    if speed is None:
        speed = spec["speed"]
    z = spec["coefficient"] * np.exp(1j * speed * TAU * t)
    return SCALE * np.array([z.real, z.imag, 0.0])


def trace_point(t, speeds=None):
    point = ZONE_A.copy()
    for i, spec in enumerate(SPECS):
        speed = None if speeds is None else speeds[i]
        point += vector_at(spec, t, speed)
    return point


def make_chain(t, speeds=None, color=None, opacities=None):
    chain = VGroup()
    start = ZONE_A.copy()
    for i, spec in enumerate(SPECS):
        speed = None if speeds is None else speeds[i]
        end = start + vector_at(spec, t, speed)
        arrow = Arrow(
            start,
            end,
            buff=0,
            color=color or spec["color"],
            stroke_width=4,
            max_tip_length_to_length_ratio=0.3,
        )
        if opacities is not None:
            arrow.set_opacity(opacities[i])
        chain.add(arrow)
        start = end
    return chain


def make_single_arrow(spec, center=ZONE_A, t=0, speed=None, color=None, stroke_width=6):
    start = center
    end = center + vector_at(spec, t, speed)
    return Arrow(
        start,
        end,
        buff=0,
        color=color or spec["color"],
        stroke_width=stroke_width,
        max_tip_length_to_length_ratio=0.3,
    )


def make_legend(order=None):
    if order is None:
        order = list(range(len(SPECS)))
    rows = VGroup()
    for i in order:
        spec = SPECS[i]
        dot = Dot(radius=0.08, color=spec["color"])
        label = Text(spec["label"], font_size=28, color=spec["color"])
        speed = Text(f"{spec['speed']:+d}", font_size=28, color=WHITE)
        rows.add(VGroup(dot, label, speed).arrange(RIGHT, buff=0.18))
    rows.arrange(DOWN, buff=0.35).move_to(ZONE_B + UP * 0.5)
    return rows


def chrono_mobject(tracker):
    line = Line([-3.5, CHRONO_Y, 0], [3.5, CHRONO_Y, 0], color=GREY, stroke_width=2)
    zero = Text("0", font_size=20).next_to(line.get_start(), DOWN)
    one = Text("1", font_size=20).next_to(line.get_end(), DOWN)
    dot = Dot([-3.5 + 7 * tracker.get_value(), CHRONO_Y, 0], color=YELLOW, radius=0.07)
    label = Text(f"t = {tracker.get_value():.2f}", font_size=24).next_to(line, UP, buff=0.15)
    return VGroup(line, zero, one, dot, label)


def polygon_geometry(spec, center=ZONE_A, n=12, length=None, base_angle=None):
    if length is None:
        length = abs(spec["coefficient"]) * SCALE
    if base_angle is None:
        base_angle = np.angle(spec["coefficient"])
    vectors = [
        length * np.array([np.cos(base_angle + i * TAU / n), np.sin(base_angle + i * TAU / n), 0])
        for i in range(n)
    ]
    points = [center.copy()]
    for vector in vectors:
        points.append(points[-1] + vector)
    shift = center - np.mean(points[:-1], axis=0)
    star_centers = [center + vector / 2 for vector in vectors]
    polygon_centers = [points[i] + shift + vectors[i] / 2 for i in range(n)]
    return vectors, star_centers, polygon_centers


def make_polygon_copies(spec, center=ZONE_A, n=12, length=None, base_angle=None, color=None, opacity=0.35):
    vectors, star_centers, polygon_centers = polygon_geometry(spec, center, n, length, base_angle)
    copies = VGroup()
    for vector in vectors:
        arrow = Arrow(
            center,
            center + vector,
            buff=0,
            color=color or spec["color"],
            stroke_width=3,
            max_tip_length_to_length_ratio=0.3,
        )
        arrow.set_opacity(opacity)
        copies.add(arrow)
    return copies, star_centers, polygon_centers


class IdeeClePrototype(MovingCameraScene):
    def construct(self):
        clock = 0.0

        def wait_until(target):
            nonlocal clock
            if target > clock:
                self.wait(target - clock)
                clock = target

        def play_between(start, end, *animations, rate_func=smooth):
            nonlocal clock
            wait_until(start)
            self.play(*animations, run_time=end - start, rate_func=rate_func)
            clock = end

        drawing = ParametricFunction(
            lambda t: trace_point(t),
            t_range=[0, 1],
            color=WHITE,
            stroke_width=3,
        )
        drawing.set_fill(WHITE, opacity=0)
        chrono_track = ValueTracker(0)
        chrono = always_redraw(lambda: chrono_mobject(chrono_track))

        self.add(chrono)
        play_between(0.0, 1.4, Create(drawing), rate_func=linear)

        start_point = trace_point(0)
        start_dot = Dot(start_point, color=WHITE, radius=0.08)
        tick = Line(
            start_point + np.array([-0.12, 0.12, 0]),
            start_point + np.array([0.12, -0.12, 0]),
            color=WHITE,
            stroke_width=3,
        )
        moving_dot = always_redraw(
            lambda: Dot(trace_point(chrono_track.get_value()), color=WHITE, radius=0.08)
        )
        self.add(start_dot, tick, moving_dot)
        play_between(2.6, 4.3, chrono_track.animate.set_value(1), rate_func=linear)
        play_between(4.3, 4.7, Flash(tick, color=WHITE, line_length=0.2, num_lines=8))
        wait_until(5.6)

        play_between(
            5.6,
            6.2,
            drawing.animate.set_stroke(opacity=0.3),
            FadeOut(chrono),
            FadeOut(moving_dot),
        )

        chain_static = make_chain(0)
        play_between(
            6.2,
            7.3,
            LaggedStart(*[FadeIn(arrow) for arrow in chain_static], lag_ratio=0.2),
            rate_func=linear,
        )

        chain_track = ValueTracker(0)
        dynamic_chain = always_redraw(lambda: make_chain(chain_track.get_value()))
        pointer = always_redraw(
            lambda: Dot(trace_point(chain_track.get_value()), color=WHITE, radius=0.07)
        )
        legend = make_legend()
        self.remove(*chain_static)
        self.add(dynamic_chain, pointer)
        play_between(7.3, 7.7, FadeIn(legend))
        play_between(7.7, 9.3, chain_track.animate.set_value(1), rate_func=linear)

        grey_chain = make_chain(0, color=GREY)
        question = Text("?", font_size=60).next_to(grey_chain, UP, buff=0.3)
        play_between(
            9.3,
            9.8,
            FadeOut(dynamic_chain),
            FadeOut(pointer),
            FadeIn(grey_chain),
            FadeIn(question),
        )
        self.remove(dynamic_chain, pointer)
        wait_until(11.1)

        play_between(
            11.1,
            11.5,
            FadeOut(question),
            grey_chain[0].animate.set_color(YELLOW).set_opacity(1),
        )
        play_between(
            13.1,
            13.5,
            *[arrow.animate.set_opacity(0.25) for arrow in grey_chain[1:]],
        )
        play_between(
            13.5,
            14.0,
            self.camera.frame.animate.scale(1 / 1.5).move_to(ZONE_A),
        )
        c0_label = Text("c₀", font_size=36, color=YELLOW).next_to(grey_chain[0], UP, buff=0.2)
        play_between(14.0, 14.3, FadeIn(c0_label))
        wait_until(14.5)
        play_between(
            14.5,
            15.0,
            self.camera.frame.animate.scale(1.5).move_to(ORIGIN),
        )

        counters = VGroup()
        for i, row in enumerate(legend):
            speed = SPECS[i]["speed"]
            counter = always_redraw(
                lambda row=row, speed=speed, spec=SPECS[i]: Text(
                    "0" if speed == 0 else f"{speed * chrono_track.get_value():+.0f}",
                    font_size=28,
                    color=spec["color"],
                ).next_to(row, RIGHT, buff=0.3)
            )
            counters.add(counter)
        play_between(15.9, 16.3, LaggedStart(*[FadeIn(counter) for counter in counters], lag_ratio=0.1))

        chrono_track.set_value(0)
        self.add(chrono)
        play_between(16.9, 18.4, chrono_track.animate.set_value(1), rate_func=linear)
        wait_until(18.6)

        play_between(
            18.6,
            19.0,
            FadeOut(grey_chain),
            FadeOut(c0_label),
            FadeOut(legend),
            FadeOut(counters),
            FadeOut(chrono),
            FadeOut(drawing),
            FadeOut(start_dot),
            FadeOut(tick),
        )
        blue_arrow = make_single_arrow(SPECS[1], color=BLUE)
        self.add(blue_arrow)

        copies, star_centers, polygon_centers = make_polygon_copies(
            SPECS[1], base_angle=0, color=BLUE, opacity=0.35
        )
        play_between(
            19.6,
            20.3,
            Rotate(
                blue_arrow,
                angle=TAU,
                about_point=ZONE_A,
                rate_func=lambda t: np.floor(t * 12) / 12,
            ),
            LaggedStart(*[FadeIn(copy) for copy in copies], lag_ratio=0.08),
            rate_func=linear,
        )
        play_between(
            20.3,
            22.1,
            *[copy.animate.shift(target - copy.get_center()) for copy, target in zip(copies, polygon_centers)],
        )
        end_dot = Dot(polygon_centers[0] - (star_centers[0] - ZONE_A), color=WHITE, radius=0.08)
        play_between(22.1, 22.5, FadeIn(end_dot), FadeOut(blue_arrow))
        sum_text = Text("somme = 0", font_size=36).move_to(ZONE_B)
        play_between(23.6, 24.0, Write(sum_text))
        wait_until(24.4)

        play_between(
            24.4,
            25.2,
            FadeOut(end_dot),
            FadeOut(sum_text),
            *[copy.animate.shift(target - copy.get_center()) for copy, target in zip(copies, star_centers)],
        )
        play_between(
            26.6,
            27.0,
            *[Indicate(copies[i], color=WHITE, scale_factor=1.2) for i in [0, 6]],
        )
        play_between(27.0, 27.4, FadeOut(copies[0]), FadeOut(copies[6]))
        play_between(
            27.4,
            27.8,
            *[Indicate(copies[i], color=WHITE, scale_factor=1.2) for i in [3, 9]],
        )
        play_between(27.8, 28.2, FadeOut(copies[3]), FadeOut(copies[9]))
        play_between(
            28.2,
            29.6,
            *[FadeOut(copies[i]) for i in [1, 2, 4, 5, 7, 8, 10, 11]],
        )
        moyenne_zero = Text("moyenne = 0", font_size=36).move_to(ZONE_B)
        play_between(29.6, 30.0, Write(moyenne_zero))

        c0_copies = VGroup()
        c0_vector = vector_at(SPECS[0], 0)
        for _ in range(12):
            copy = Arrow(
                ZONE_A,
                ZONE_A + c0_vector,
                buff=0,
                color=YELLOW,
                stroke_width=3,
                max_tip_length_to_length_ratio=0.3,
            )
            copy.set_opacity(0.2)
            c0_copies.add(copy)
        c0_main = make_single_arrow(SPECS[0], color=YELLOW)
        play_between(
            31.4,
            32.0,
            LaggedStart(*[FadeIn(copy) for copy in c0_copies], lag_ratio=0.05),
            FadeIn(c0_main),
        )
        average_text = Text("moyenne = c₀", font_size=36, color=YELLOW).move_to(ZONE_B)
        halo = Circle(radius=0.45, color=YELLOW).move_to(ZONE_A + c0_vector / 2)
        play_between(32.4, 32.7, FadeOut(moyenne_zero), Create(halo))
        play_between(32.7, 33.0, Write(average_text))
        wait_until(33.6)

        play_between(
            33.6,
            34.2,
            FadeIn(drawing),
            FadeOut(c0_copies),
            FadeOut(halo),
            FadeOut(average_text),
        )
        dots40 = VGroup(
            *[Dot(trace_point(t), color=WHITE, radius=0.045) for t in np.linspace(0, 1, 40, endpoint=False)]
        )
        play_between(
            35.1,
            35.7,
            LaggedStart(*[FadeIn(dot) for dot in dots40], lag_ratio=0.02),
        )
        average_point = ZONE_A + c0_vector
        play_between(
            36.4,
            37.2,
            *[dot.animate.move_to(average_point) for dot in dots40],
        )
        play_between(37.2, 37.6, Flash(average_point, color=YELLOW, line_length=0.3, num_lines=12))
        wait_until(37.9)

        chain_return = make_chain(0)
        play_between(
            37.9,
            38.6,
            FadeOut(dots40),
            FadeOut(drawing),
            FadeOut(c0_main),
            FadeIn(chain_return),
        )
        play_between(
            39.0,
            39.5,
            chain_return[4].animate.set_color(RED).set_opacity(1),
            *[arrow.animate.set_opacity(0.25) for arrow in chain_return[:4]],
        )
        c3_copies, c3_star, c3_polygon = make_polygon_copies(
            SPECS[4], color=RED, opacity=0.35
        )
        play_between(
            39.8,
            40.3,
            LaggedStart(*[FadeIn(copy) for copy in c3_copies], lag_ratio=0.08),
        )
        play_between(
            40.3,
            41.5,
            *[copy.animate.shift(target - copy.get_center()) for copy, target in zip(c3_copies, c3_polygon)],
        )
        sum_zero_g = Text("somme = 0", font_size=36, color=RED).move_to(ZONE_B)
        strike = Line(sum_zero_g.get_left(), sum_zero_g.get_right(), color=RED, stroke_width=3)
        play_between(41.5, 42.0, Write(sum_zero_g), Create(strike))
        sauf = Text("Sauf si...", font_size=48).move_to(ZONE_A + UP * 2.5)
        play_between(43.0, 43.5, Write(sauf))
        wait_until(46.0)

        counter3 = Text("+3", font_size=48, color=RED).move_to(ZONE_B)
        play_between(
            46.0,
            46.8,
            FadeOut(c3_copies),
            FadeOut(sum_zero_g),
            FadeOut(strike),
            FadeOut(sauf),
            *[arrow.animate.set_opacity(1) for arrow in chain_return],
        )
        play_between(46.8, 47.2, Write(counter3))
        wait_until(50.0)

        dial = VGroup(
            Circle(radius=0.45, color=WHITE),
            Text("rotation : -3", font_size=32),
        ).arrange(DOWN, buff=0.2).move_to(ZONE_B + DOWN * 1.5)
        play_between(50.0, 50.5, FadeIn(dial))
        wait_until(51.1)

        grid = NumberPlane(
            x_range=[-6, 6, 1],
            y_range=[-4, 4, 1],
            background_line_style={"stroke_color": GREY, "stroke_width": 1},
            axis_config={"stroke_color": GREY, "stroke_width": 1},
        ).move_to(ZONE_A)
        drawing.set_stroke(WHITE, opacity=1)
        drawing.set_fill(WHITE, opacity=0)
        rotation_group = VGroup(grid, drawing, chain_return)
        self.add(grid, drawing)
        play_between(
            51.1,
            53.1,
            Rotate(rotation_group, angle=-3 * TAU, about_point=ZONE_A),
            rate_func=linear,
        )
        wait_until(53.1)

        play_between(
            53.1,
            53.6,
            self.camera.frame.animate.scale(1 / 1.5).move_to(ZONE_A),
        )
        halo_red = Circle(radius=0.6, color=RED).move_to(chain_return[4].get_center())
        play_between(53.6, 54.0, Create(halo_red))
        wait_until(54.5)
        play_between(
            54.5,
            55.0,
            self.camera.frame.animate.scale(1.5).move_to(ORIGIN),
            FadeOut(halo_red),
        )
        wait_until(56.6)

        order = [4, 3, 1, 2, 0]
        values = [0, -1, -2, -4, -3]
        rows_after = VGroup()
        for i, value in zip(order, values):
            spec = SPECS[i]
            dot = Dot(radius=0.08, color=spec["color"])
            label = Text(spec["label"], font_size=28, color=spec["color"])
            counter = Text(f"{value:+d}" if value else "0", font_size=28, color=WHITE)
            rows_after.add(VGroup(dot, label, counter).arrange(RIGHT, buff=0.25))
        rows_after.arrange(DOWN, buff=0.35).move_to(ZONE_B + UP * 0.5)
        play_between(
            56.6,
            57.4,
            FadeOut(counter3),
            FadeOut(dial),
            LaggedStart(*[FadeIn(row) for row in rows_after], lag_ratio=0.15),
        )
        wait_until(58.8)

        relative_speeds = [-3, -2, -4, -1, 0]
        relative_track = ValueTracker(0)
        relative_chain = always_redraw(
            lambda: make_chain(relative_track.get_value(), speeds=relative_speeds)
        )
        self.remove(grid, drawing, chain_return)
        self.add(relative_chain)
        play_between(58.8, 59.9, relative_track.animate.set_value(1), rate_func=linear)
        wait_until(59.9)

        final_chain = make_chain(0, speeds=relative_speeds)
        self.remove(relative_chain)
        self.add(final_chain)
        polygon_groups = VGroup()
        for i in range(4):
            spec = SPECS[i]
            center = final_chain[i].get_center()
            length = abs(vector_at(spec, 0))
            group, _, _ = make_polygon_copies(
                spec,
                center=center,
                length=length,
                base_angle=np.angle(spec["coefficient"]),
                opacity=0.35,
            )
            polygon_groups.add(group)
        play_between(
            59.9,
            60.6,
            LaggedStart(*[FadeIn(group) for group in polygon_groups], lag_ratio=0.15),
        )
        play_between(
            60.6,
            61.2,
            FadeOut(polygon_groups),
            *[FadeOut(final_chain[i]) for i in range(4)],
        )
        red_arrow = final_chain[4]
        play_between(61.2, 61.7, red_arrow.animate.move_to(ZONE_A))
        wait_until(61.7)

        play_between(
            61.7,
            62.2,
            FadeOut(rows_after),
            FadeOut(red_arrow),
        )

        c_part = Text("cₙ =", font_size=28)
        int_part = Text("∫ f(t)", font_size=28)
        exp_part = Text("e^(−2πint)", font_size=28)
        dt_part = Text("dt", font_size=28)
        formula = VGroup(c_part, int_part, exp_part, dt_part).arrange(RIGHT, buff=0.15)
        formula.move_to(ZONE_B + UP * 0.8)
        play_between(62.2, 64.4, Write(formula))

        brace_exp = Brace(exp_part, DOWN, color=YELLOW)
        label_exp = Text("tourner à l'envers", font_size=24, color=YELLOW).next_to(brace_exp, DOWN)
        reverse_chain = make_chain(0)
        self.add(reverse_chain)
        play_between(
            64.6,
            65.6,
            GrowFromCenter(brace_exp),
            Write(label_exp),
            Rotate(reverse_chain, angle=-TAU, about_point=ZONE_A),
            rate_func=linear,
        )

        integral_group = VGroup(int_part, exp_part, dt_part)
        brace_int = Brace(integral_group, DOWN, color=GREEN).shift(DOWN * 0.6)
        label_int = Text("faire la moyenne", font_size=24, color=GREEN).next_to(brace_int, DOWN)
        play_between(66.8, 67.3, GrowFromCenter(brace_int), Write(label_int))
        wait_until(67.9)

        n_label = Text("n = 3", font_size=36).next_to(formula, DOWN, buff=0.8)
        red_iso = make_single_arrow(SPECS[4], color=RED)
        play_between(
            67.9,
            68.3,
            FadeOut(brace_exp),
            FadeOut(label_exp),
            FadeOut(brace_int),
            FadeOut(label_int),
            FadeOut(reverse_chain),
            FadeIn(red_iso),
        )
        play_between(68.3, 68.7, Write(n_label))
        wait_until(68.7)

        blue_iso = make_single_arrow(SPECS[1], color=BLUE)
        play_between(
            68.7,
            69.4,
            Transform(n_label, Text("n = 1", font_size=36).next_to(formula, DOWN, buff=0.8)),
            FadeOut(red_iso),
            FadeIn(blue_iso),
        )
        green_iso = make_single_arrow(SPECS[2], color=GREEN)
        play_between(
            69.4,
            70.1,
            Transform(n_label, Text("n = -1", font_size=36).next_to(formula, DOWN, buff=0.8)),
            FadeOut(blue_iso),
            FadeIn(green_iso),
        )
        violet_iso = make_single_arrow(SPECS[3], color=PURPLE)
        play_between(
            70.1,
            71.0,
            Transform(n_label, Text("n = 2", font_size=36).next_to(formula, DOWN, buff=0.8)),
            FadeOut(green_iso),
            FadeIn(violet_iso),
        )
        wait_until(71.0)

        assert abs(clock - 71.0) < 0.01
