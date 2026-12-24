import numpy as np
from manim import *


class MoyennePrototype(Scene):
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

        origin = ORIGIN
        freqs = [0, 1, -1, 2, -2]
        lengths = [0.8, 1.0, 0.8, 0.5, 0.4]
        phases = [0.4, 0.0, 0.5, 1.0, 1.5]
        colors = [YELLOW, YELLOW, GREEN, BLUE, RED]
        time_tracker = ValueTracker(0)
        avg_time = ValueTracker(0)

        def chain_points(t):
            points = [origin]
            for length, phase, freq in zip(lengths, phases, freqs):
                theta = phase + TAU * freq * t
                points.append(
                    points[-1]
                    + length * np.array([np.cos(theta), np.sin(theta), 0])
                )
            return points

        static_arrow = Arrow(origin, chain_points(0)[1], buff=0, color=YELLOW, stroke_width=4)
        rotating_arrows = [
            always_redraw(
                lambda j=j: Arrow(
                    chain_points(time_tracker.get_value())[j],
                    chain_points(time_tracker.get_value())[j + 1],
                    buff=0,
                    color=colors[j],
                    stroke_width=4,
                )
            )
            for j in range(1, len(freqs))
        ]
        tip = always_redraw(
            lambda: Dot(chain_points(time_tracker.get_value())[-1], color=WHITE, radius=0.08)
        )
        path = ParametricFunction(
            lambda t: chain_points(t)[-1],
            t_range=[0, 1],
            color=GREEN,
            stroke_width=4,
        )

        c0_complex = lengths[0] * np.exp(1j * phases[0])
        rotating_coeffs = [
            lengths[j] * np.exp(1j * phases[j]) for j in range(1, len(freqs))
        ]

        def avg_rot(T):
            if T < 1e-6:
                total = sum(rotating_coeffs)
            else:
                total = 0j
                for j in range(1, len(freqs)):
                    k = freqs[j]
                    coeff = lengths[j] * np.exp(1j * phases[j])
                    total += coeff * (np.exp(1j * TAU * k * T) - 1) / (1j * TAU * k * T)
            return np.array([total.real, total.imag, 0])

        avg_dot = always_redraw(
            lambda: Dot(origin + avg_rot(avg_time.get_value()), color=WHITE, radius=0.12)
        )
        c0_dot = Dot(
            origin + np.array([c0_complex.real, c0_complex.imag, 0]),
            color=YELLOW,
            radius=0.12,
        )
        zero_label = MathTex("0", font_size=64).next_to(origin, DOWN, buff=0.2)
        c0_label = MathTex("C_0", font_size=64).next_to(c0_dot, RIGHT, buff=0.2)

        demo_center = RIGHT * 3.5
        demo_circle = Circle(radius=0.8, color=GREY_D, stroke_width=2).move_to(demo_center)
        demo_angle = ValueTracker(0)

        def demo_point():
            theta = demo_angle.get_value()
            return demo_center + 0.8 * np.array([np.cos(theta), np.sin(theta), 0])

        demo_arrow = always_redraw(
            lambda: Arrow(demo_center, demo_point(), buff=0, color=WHITE, stroke_width=3)
        )
        demo_tip = always_redraw(lambda: Dot(demo_point(), color=WHITE, radius=0.08))
        cardinal_dots = VGroup(
            *[
                Dot(demo_center + 0.8 * np.array([np.cos(a), np.sin(a), 0]), color=WHITE)
                for a in [0, PI / 2, PI, 3 * PI / 2]
            ]
        )

        play_between(
            0.37,
            1.0,
            FadeIn(path),
            FadeIn(static_arrow),
            FadeIn(VGroup(*rotating_arrows)),
            FadeIn(tip),
            FadeIn(c0_dot),
        )
        play_between(1.37, 2.13, Indicate(VGroup(*rotating_arrows)))
        play_between(2.13, 2.6, FadeIn(avg_dot))
        play_between(2.6, 5.43, avg_time.animate.set_value(1), rate_func=linear)
        play_between(5.43, 5.73, Write(zero_label))
        play_between(6.23, 6.8, FadeIn(demo_circle), FadeIn(demo_arrow), FadeIn(demo_tip))
        play_between(6.8, 8.37, demo_angle.animate.set_value(TAU), rate_func=linear)
        play_between(8.37, 9.0, FadeIn(cardinal_dots))
        wait_until(11.35)
        play_between(
            11.35,
            12.0,
            FadeOut(demo_circle),
            FadeOut(demo_arrow),
            FadeOut(demo_tip),
            FadeOut(cardinal_dots),
            Indicate(zero_label),
        )
        play_between(
            13.19,
            14.0,
            FadeOut(VGroup(*rotating_arrows)),
            FadeOut(tip),
            Indicate(static_arrow),
            Indicate(c0_dot),
        )
        play_between(15.35, 16.0, Write(c0_label))
        play_between(16.85, 17.5, Indicate(path))
        play_between(18.21, 18.8, Indicate(c0_dot))
        play_between(18.8, 19.4, FadeOut(avg_dot), FadeOut(zero_label))
        wait_until(20.0)

        assert abs(clock - 20.0) < 0.01
