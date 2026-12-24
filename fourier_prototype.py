import numpy as np
from manim import *


class FourierPrototype(Scene):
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

        def point(center, radius, angle):
            return center + radius * np.array([np.cos(angle), np.sin(angle), 0])

        phase = PI / 4
        center = np.array([0, 0.2, 0])
        radius1 = 1.9
        radius2 = 0.8
        angle1 = ValueTracker(phase)
        angle2 = ValueTracker(0)

        def p1():
            return point(center, radius1, angle1.get_value())

        def p2():
            return p1() + point(ORIGIN, radius2, angle2.get_value())

        circle1 = Circle(radius=radius1, color=GREY_D, stroke_width=2).move_to(center)
        arrow1 = always_redraw(
            lambda: Arrow(center, p1(), buff=0, color=YELLOW, stroke_width=4)
        )
        tip1 = always_redraw(lambda: Dot(p1(), color=YELLOW, radius=0.06))
        arrow2 = always_redraw(
            lambda: Arrow(p1(), p2(), buff=0, color=GREEN, stroke_width=4)
        )
        tip2 = always_redraw(lambda: Dot(p2(), color=GREEN, radius=0.06))

        perpendicular = np.array([-np.sin(phase), np.cos(phase), 0])
        length_indicator = DoubleArrow(
            center + 0.15 * perpendicular,
            point(center, radius1, phase) + 0.15 * perpendicular,
            buff=0,
            color=WHITE,
            stroke_width=2,
        )
        angle_indicator = Arc(
            radius=0.7,
            start_angle=0,
            angle=phase,
            arc_center=center,
            color=WHITE,
            stroke_width=2,
        )
        speed_indicator = CurvedArrow(
            start_point=point(center, radius1 + 0.35, phase),
            end_point=point(center, radius1 + 0.35, phase + PI / 2),
            angle=-PI / 3,
            color=WHITE,
            stroke_width=2,
        )
        pos_indicator = CurvedArrow(
            start_point=point(center, radius1 + 0.35, phase),
            end_point=point(center, radius1 + 0.35, phase + PI / 2),
            angle=-PI / 3,
            color=GREEN,
            stroke_width=2,
        )
        neg_indicator = CurvedArrow(
            start_point=point(center, radius1 + 0.35, phase + PI / 2),
            end_point=point(center, radius1 + 0.35, phase),
            angle=-PI / 3,
            color=RED,
            stroke_width=2,
        )
        reverse_path = ParametricFunction(
            lambda t: center
            + radius1 * np.array([np.cos(phase - t), np.sin(phase - t), 0])
            + radius2 * np.array([np.cos(3 * t), -np.sin(3 * t), 0]),
            t_range=[0, TAU],
            color=GREEN,
            stroke_width=3,
        )

        history_title = Text(
            "Ptolémée, vers 150 apr. J.-C.", font="DejaVu Sans", font_size=32
        )
        history_title.to_edge(UP)
        epicycles = Text("épicycles", font="DejaVu Sans", font_size=40, color=YELLOW)
        epicycles.to_edge(DOWN).shift(UP * 0.7)

        play_between(0.0, 0.8, FadeIn(arrow1), FadeIn(tip1))
        wait_until(2.61)
        play_between(2.61, 3.0, FadeIn(length_indicator))
        play_between(3.4, 3.8, FadeOut(length_indicator))
        play_between(4.93, 5.3, FadeIn(angle_indicator))
        play_between(5.7, 6.1, FadeOut(angle_indicator))
        play_between(6.1, 6.5, FadeIn(speed_indicator))
        play_between(6.6, 7.01, FadeOut(speed_indicator))
        play_between(
            7.67,
            10.35,
            angle1.animate.set_value(phase + TAU),
            Create(circle1),
            rate_func=linear,
        )
        play_between(11.25, 12.0, FadeIn(arrow2), FadeIn(tip2))
        play_between(
            12.0,
            15.75,
            angle1.animate.set_value(phase + 2 * TAU),
            angle2.animate.set_value(3 * TAU),
            rate_func=linear,
        )
        play_between(16.17, 16.6, Indicate(tip2, color=GREEN, scale_factor=1.5))
        wait_until(19.19)
        play_between(
            19.19,
            22.47,
            angle1.animate.set_value(phase + TAU),
            angle2.animate.set_value(0),
            Create(reverse_path),
            rate_func=linear,
        )
        play_between(22.93, 23.4, FadeIn(pos_indicator))
        play_between(24.5, 25.0, FadeOut(pos_indicator))
        play_between(25.0, 25.5, FadeIn(neg_indicator))
        play_between(26.2, 26.65, FadeOut(neg_indicator))
        play_between(27.41, 28.2, FadeIn(history_title))
        play_between(33.53, 34.2, FadeIn(epicycles))
        play_between(35.65, 36.1, Indicate(circle1, color=YELLOW))
        play_between(38.67, 39.2, FadeOut(reverse_path))
        wait_until(40.0)

        assert abs(clock - 40.0) < 0.01
