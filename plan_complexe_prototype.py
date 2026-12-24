import numpy as np
from manim import *


class PlanComplexePrototype(Scene):
    def construct(self):
        frame_rate = 30
        clock_frame = 0
        srt_offset = 71.9

        def target_frame(target):
            return round((target - srt_offset) * frame_rate)

        def wait_until(target):
            nonlocal clock_frame
            frame = target_frame(target)
            if frame > clock_frame:
                frames = frame - clock_frame
                duration = (frames - 0.001) / frame_rate
                self.play(Wait(run_time=duration, frozen_frame=False))
                clock_frame = frame

        def play_between(start, end, *animations, rate_func=smooth):
            nonlocal clock_frame
            wait_until(start)
            frame = target_frame(end)
            frames = frame - clock_frame
            self.play(
                *animations,
                run_time=(frames - 0.001) / frame_rate,
                rate_func=rate_func,
            )
            clock_frame = frame

        origin = LEFT * 2 + DOWN * 0.2
        angle = ValueTracker(0)
        radius = ValueTracker(1.35)
        second_angle = ValueTracker(-PI / 3)
        second_offset = ValueTracker(0)

        def tip():
            theta = angle.get_value()
            return origin + radius.get_value() * np.array([np.cos(theta), np.sin(theta), 0])

        def second_start():
            return origin + second_offset.get_value() * (tip() - origin)

        def second_tip():
            theta = second_angle.get_value()
            return second_start() + 0.75 * np.array([np.cos(theta), np.sin(theta), 0])

        main_arrow = always_redraw(
            lambda: Arrow(origin, tip(), buff=0, color=YELLOW, stroke_width=5)
        )
        main_dot = always_redraw(lambda: Dot(tip(), color=YELLOW, radius=0.07))
        second_arrow = always_redraw(
            lambda: Arrow(second_start(), second_tip(), buff=0, color=GREEN, stroke_width=4)
        )
        second_dot = always_redraw(lambda: Dot(second_tip(), color=GREEN, radius=0.06))

        play_between(71.9, 72.4, FadeIn(main_arrow), FadeIn(main_dot))
        play_between(72.4, 75.8, angle.animate.set_value(TAU), rate_func=linear)

        plane = NumberPlane(
            x_range=[-3, 3, 1],
            y_range=[-2.5, 2.5, 1],
            x_length=6,
            y_length=5,
            background_line_style={"stroke_color": GREY_D, "stroke_width": 1},
            axis_config={"color": GREY_B, "stroke_width": 2},
        ).move_to(origin)
        play_between(75.8, 76.4, FadeIn(plane))

        point_specs = [
            (origin + LEFT * 1.2 + UP * 0.8, "1"),
            (origin + RIGHT * 0.8 + UP * 1.1, "2"),
            (origin + RIGHT * 1.1 + DOWN * 0.9, "3"),
        ]
        point_groups = []
        for index, (position, label_text) in enumerate(point_specs):
            dot = Dot(position, color=WHITE, radius=0.07)
            label = Text(
                label_text, font="DejaVu Sans", font_size=28, color=WHITE
            ).next_to(dot, UP + RIGHT, buff=0.12)
            group = VGroup(dot, label)
            point_groups.append(group)
            start = 76.4 + index * 0.7
            play_between(start, start + 0.5, FadeIn(group))
        wait_until(78.8)

        unit_circle = Circle(radius=1.35, color=GREY_B, stroke_width=2).move_to(origin)
        chrono = DecimalNumber(0, mob_class=Text, font_size=36, color=WHITE)
        chrono.add_updater(
            lambda mob: mob.set_value(max(0, (angle.get_value() - TAU) / TAU))
        )
        chrono_label = Text("t =", font="DejaVu Sans", font_size=32, color=WHITE)
        chrono_group = VGroup(chrono_label, chrono).arrange(RIGHT, buff=0.15)
        chrono_group.move_to(RIGHT * 3.4 + UP * 2.3)
        play_between(
            78.8,
            79.2,
            FadeOut(VGroup(*point_groups)),
            Create(unit_circle),
            FadeIn(chrono_group),
        )
        play_between(
            79.2,
            82.2,
            angle.animate.set_value(4 * TAU),
            rate_func=linear,
        )

        formula_pos = RIGHT * 3.4 + UP * 0.4
        formula = MathTex("e", r"^{2i\pi t}", font_size=64).move_to(formula_pos)
        play_between(82.2, 82.6, FadeOut(chrono_group))
        play_between(
            82.6,
            85.6,
            LaggedStart(
                Write(formula[0]),
                Write(formula[1]),
                lag_ratio=0.35,
            ),
            rate_func=linear,
        )

        time_label = Text(
            "au temps t", font="DejaVu Sans", font_size=32, color=GREY_B
        ).next_to(formula, DOWN, buff=0.35)
        play_between(85.6, 86.1, FadeIn(time_label))
        play_between(
            86.1,
            88.7,
            Indicate(formula, color=YELLOW, scale_factor=1.12),
            angle.animate.set_value(5 * TAU),
            rate_func=linear,
        )
        play_between(88.7, 89.2, FadeOut(time_label))

        fraction_pos = RIGHT * 3.4 + DOWN * 1.5
        fraction_label = MathTex(r"\frac{1}{4}", font_size=44, color=WHITE).move_to(fraction_pos)
        half_label = MathTex(r"\frac{1}{2}", font_size=44, color=WHITE).move_to(fraction_pos)
        three_quarter_label = MathTex(r"\frac{3}{4}", font_size=44, color=WHITE).move_to(fraction_pos)
        fraction_base = 5 * TAU
        play_between(
            89.2,
            89.8,
            angle.animate.set_value(fraction_base + PI / 2),
            FadeIn(fraction_label),
            rate_func=linear,
        )
        wait_until(90.2)
        play_between(
            90.2,
            90.8,
            angle.animate.set_value(fraction_base + PI),
            Transform(fraction_label, half_label),
            rate_func=linear,
        )
        wait_until(91.2)
        play_between(
            91.2,
            91.8,
            angle.animate.set_value(fraction_base + 3 * PI / 2),
            Transform(fraction_label, three_quarter_label),
            rate_func=linear,
        )
        wait_until(92.2)
        play_between(92.2, 92.7, FadeOut(fraction_label))

        n_label = MathTex("n=1", font_size=44, color=GREEN).move_to(fraction_pos)
        play_between(92.7, 93.1, FadeIn(n_label))
        n_base = fraction_base + 3 * PI / 2
        play_between(93.1, 94.1, angle.animate.set_value(n_base + TAU), rate_func=linear)
        play_between(
            94.1,
            94.4,
            Transform(n_label, MathTex("n=2", font_size=44, color=GREEN).move_to(fraction_pos)),
        )
        play_between(94.4, 95.2, angle.animate.set_value(n_base + 2 * TAU), rate_func=linear)
        formula_n = MathTex("e", r"^{2i\pi n t}", font_size=64).move_to(formula_pos)
        play_between(
            95.2,
            96.0,
            angle.animate.set_value(n_base + 3 * TAU),
            Transform(formula, formula_n),
            rate_func=linear,
        )
        play_between(
            96.0,
            96.3,
            Transform(n_label, MathTex("n=3", font_size=44, color=GREEN).move_to(fraction_pos)),
        )
        play_between(96.3, 98.7, angle.animate.set_value(n_base + 6 * TAU), rate_func=linear)

        c_label = MathTex("c", font_size=48, color=GREEN).move_to(fraction_pos)
        play_between(98.7, 99.2, FadeOut(n_label), FadeIn(c_label))
        c_base = n_base + 6 * TAU
        play_between(
            99.2,
            102.2,
            radius.animate.set_value(1.9),
            angle.animate.set_value(c_base + PI / 3),
            unit_circle.animate.scale(1.9 / 1.35),
            rate_func=smooth,
        )
        formula_c = MathTex("c", "e", r"^{2i\pi n t}", font_size=64).move_to(formula_pos)
        play_between(102.2, 103.2, Transform(formula, formula_c))
        wait_until(104.3)

        play_between(
            104.3,
            105.0,
            second_offset.animate.set_value(1),
            FadeIn(second_arrow),
            FadeIn(second_dot),
        )
        play_between(
            105.0,
            106.5,
            second_angle.animate.set_value(-PI / 3 + TAU),
            rate_func=linear,
        )
        wait_until(107.3)

        summary = MathTex(
            r"z(t)=\sum_{k} c_k e^{2i\pi n_k t}", font_size=48, color=WHITE
        )
        summary.to_edge(DOWN, buff=0.45)
        play_between(107.3, 107.8, FadeOut(formula), FadeOut(c_label))
        play_between(107.8, 110.2, Write(summary), rate_func=linear)
        play_between(110.2, 110.5, Indicate(summary, color=YELLOW, scale_factor=1.04))

        assert clock_frame == 1158
