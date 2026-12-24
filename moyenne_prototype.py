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

        origin = LEFT * 0.5
        freqs = [0, 1, -1, 2, -2]
        lengths = [0.5, 1.6, 1.1, 0.65, 0.5]
        phases = [0.2, 0.0, 0.5, 1.0, 1.5]
        colors = [WHITE, YELLOW, GREEN, BLUE, RED]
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

        arrow_mobjects = [
            always_redraw(
                lambda j=j: Arrow(
                    chain_points(time_tracker.get_value())[j],
                    chain_points(time_tracker.get_value())[j + 1],
                    buff=0,
                    color=colors[j],
                    stroke_width=4,
                )
            )
            for j in range(len(freqs))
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

        speeds_label = MathTex(r"0,\;1,\;-1,\;2,\;-2", font_size=56).to_edge(DOWN)
        coeff_label = MathTex("C_k", font_size=64).to_edge(DOWN)
        zero_label = MathTex("0", font_size=64).next_to(origin, DOWN, buff=0.2)
        c0_label = MathTex("C_0", font_size=64).next_to(c0_dot, RIGHT, buff=0.2)

        play_between(
            0.45,
            1.0,
            FadeIn(VGroup(*arrow_mobjects)),
            FadeIn(tip),
            FadeIn(speeds_label),
        )
        play_between(1.0, 6.31, time_tracker.animate.set_value(0.6), rate_func=linear)
        play_between(6.31, 6.73, FadeOut(speeds_label))
        play_between(6.73, 7.63, Write(coeff_label))
        play_between(7.63, 8.53, time_tracker.animate.set_value(0.7), rate_func=linear)
        play_between(8.91, 9.81, time_tracker.animate.set_value(0.8), rate_func=linear)
        play_between(9.81, 11.15, time_tracker.animate.set_value(1), rate_func=linear)
        play_between(
            11.15,
            13.15,
            time_tracker.animate.set_value(2),
            Create(path),
            rate_func=linear,
        )
        play_between(13.15, 13.6, FadeOut(coeff_label))
        play_between(13.6, 14.63, Indicate(path))
        play_between(15.35, 16.0, Indicate(VGroup(*arrow_mobjects)))
        play_between(19.11, 20.0, Indicate(arrow_mobjects[0], color=WHITE))
        play_between(23.91, 24.6, Write(c0_label))
        play_between(25.67, 26.71, Indicate(VGroup(*arrow_mobjects[1:])))
        play_between(28.37, 29.0, FadeIn(avg_dot), FadeIn(c0_dot))
        play_between(29.37, 33.43, avg_time.animate.set_value(1), rate_func=linear)
        play_between(33.43, 33.73, Write(zero_label))
        play_between(34.23, 38.85, time_tracker.animate.set_value(3), rate_func=linear)
        play_between(
            39.35,
            40.69,
            FadeOut(VGroup(*arrow_mobjects)),
            FadeOut(tip),
        )
        play_between(41.19, 42.0, Indicate(c0_dot, color=YELLOW))
        play_between(43.35, 44.2, Indicate(c0_label))
        play_between(44.85, 46.21, Indicate(path))
        play_between(47.73, 49.0, FadeOut(avg_dot), FadeOut(zero_label))
        wait_until(54.0)

        assert abs(clock - 54.0) < 0.01
