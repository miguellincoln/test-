import numpy as np
from manim import *


class ComplexePrototype(Scene):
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

        origin = LEFT * 2
        angle = ValueTracker(0)
        radius = ValueTracker(1)
        phase = ValueTracker(0)
        angle2 = ValueTracker(0)
        radius2 = ValueTracker(0.6)

        def p1():
            theta = phase.get_value() + angle.get_value()
            return origin + radius.get_value() * np.array([np.cos(theta), np.sin(theta), 0])

        def p2():
            theta2 = angle2.get_value()
            return p1() + radius2.get_value() * np.array([np.cos(theta2), np.sin(theta2), 0])

        plane = NumberPlane(
            x_range=[-3, 3, 1],
            y_range=[-3, 3, 1],
            x_length=7,
            y_length=7,
            background_line_style={"stroke_color": GREY_D, "stroke_width": 1},
            axis_config={"color": GREY_B},
        ).move_to(origin)
        unit_circle = Circle(radius=1, color=GREY_D, stroke_width=2).move_to(origin)
        arrow1 = always_redraw(
            lambda: Arrow(origin, p1(), buff=0, color=YELLOW, stroke_width=4)
        )
        tip1 = always_redraw(lambda: Dot(p1(), color=YELLOW, radius=0.06))
        arrow2 = always_redraw(
            lambda: Arrow(p1(), p2(), buff=0, color=GREEN, stroke_width=4)
        )
        tip2 = always_redraw(lambda: Dot(p2(), color=GREEN, radius=0.06))

        z_dot = Dot(origin + np.array([1, 1, 0]), color=WHITE)
        z_label = MathTex("z").next_to(z_dot, RIGHT)

        perpendicular = UP
        length_indicator = DoubleArrow(
            origin + 0.15 * perpendicular,
            origin + RIGHT + 0.15 * perpendicular,
            buff=0,
            color=WHITE,
            stroke_width=2,
        )
        angle_indicator = Arc(
            radius=0.4,
            start_angle=0,
            angle=PI / 4,
            arc_center=origin,
            color=WHITE,
            stroke_width=2,
        )

        formula_pos = RIGHT * 3.5 + DOWN * 0.5
        formula_t = MathTex(r"e^{2i\pi t}", font_size=72).move_to(formula_pos)
        formula_n = MathTex(r"e^{2i\pi N t}", font_size=72).move_to(formula_pos)
        formula_c = MathTex(r"C\,e^{2i\pi N t}", font_size=72).move_to(formula_pos)
        summary = MathTex(r"z(t)=\sum_{k} C_k e^{2i\pi N_k t}", font_size=56)
        summary.to_edge(DOWN)

        play_between(0.0, 0.8, FadeIn(arrow1), FadeIn(tip1))
        play_between(0.8, 2.17, angle.animate.set_value(TAU), rate_func=linear)
        play_between(2.75, 4.23, FadeIn(plane), Create(unit_circle))
        play_between(4.37, 4.8, FadeIn(z_dot), Write(z_label))
        play_between(5.43, 5.83, FadeOut(z_dot), FadeOut(z_label))
        play_between(5.83, 6.2, FadeIn(length_indicator))
        play_between(6.4, 6.81, FadeOut(length_indicator))
        play_between(
            6.81,
            7.89,
            phase.animate.set_value(PI / 4),
            FadeIn(angle_indicator),
            rate_func=linear,
        )
        play_between(
            7.89,
            8.89,
            angle.animate.set_value(TAU),
            FadeOut(angle_indicator),
            rate_func=linear,
        )
        play_between(9.23, 10.2, Write(formula_t))
        play_between(12.65, 13.65, angle.animate.set_value(2 * TAU), rate_func=linear)
        play_between(14.37, 14.99, Indicate(formula_t))
        play_between(
            20.49,
            22.21,
            angle.animate.set_value(5 * TAU),
            Transform(formula_t, formula_n),
            rate_func=linear,
        )
        play_between(
            28.01,
            28.93,
            radius.animate.set_value(1.6),
            unit_circle.animate.scale(1.6),
            rate_func=linear,
        )
        play_between(
            28.93,
            30.47,
            phase.animate.increment_value(PI / 3),
            Transform(formula_t, formula_c),
            rate_func=linear,
        )
        play_between(31.31, 32.0, FadeIn(arrow2), FadeIn(tip2))
        play_between(
            32.0,
            33.79,
            angle.animate.set_value(6 * TAU),
            angle2.animate.set_value(3 * TAU),
            rate_func=linear,
        )
        play_between(34.31, 35.0, FadeOut(formula_t), Write(summary))
        play_between(36.61, 36.93, Indicate(summary))
        wait_until(37.0)

        assert abs(clock - 37.0) < 0.01
