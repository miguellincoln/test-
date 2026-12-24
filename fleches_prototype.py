import numpy as np
from manim import *


class FlechesPrototype(Scene):
    def construct(self):
        clock = 0.0
        srt_offset = 30.6

        def local_time(target):
            return target - srt_offset

        def wait_until(target):
            nonlocal clock
            target = local_time(target)
            if target > clock:
                self.wait(target - clock)
                clock = target

        def play_between(start, end, *animations, rate_func=smooth):
            nonlocal clock
            wait_until(start)
            self.play(*animations, run_time=end - start, rate_func=rate_func)
            clock = local_time(end)

        center = ORIGIN
        length = ValueTracker(2.2)
        main_angle = ValueTracker(PI / 4)
        second_angle = ValueTracker(-PI / 3)
        second_offset = ValueTracker(0)

        def main_tip():
            angle = main_angle.get_value()
            return center + length.get_value() * np.array([np.cos(angle), np.sin(angle), 0])

        def second_start():
            return center + second_offset.get_value() * (main_tip() - center)

        def second_tip():
            angle = second_angle.get_value()
            return second_start() + 0.9 * np.array([np.cos(angle), np.sin(angle), 0])

        main_arrow = always_redraw(
            lambda: Arrow(center, main_tip(), buff=0, color=YELLOW, stroke_width=5)
        )
        main_dot = always_redraw(lambda: Dot(main_tip(), color=YELLOW, radius=0.07))
        second_arrow = always_redraw(
            lambda: Arrow(second_start(), second_tip(), buff=0, color=GREEN, stroke_width=4)
        )
        second_dot = always_redraw(lambda: Dot(second_tip(), color=GREEN, radius=0.06))

        grid = NumberPlane(
            x_range=[-6, 6, 1],
            y_range=[-4, 4, 1],
            x_length=12,
            y_length=8,
            background_line_style={"stroke_color": GREY_D, "stroke_width": 1},
            axis_config={"color": GREY_D, "stroke_width": 1},
        )
        scatter_points = [
            LEFT * 4 + UP * 2,
            RIGHT * 4 + UP * 1.5,
            LEFT * 3 - UP * 2,
            RIGHT * 3 - UP * 1.5,
            UP * 3,
            DOWN * 3,
        ]
        scatter = VGroup(*[Dot(point, color=GREY_B, radius=0.05) for point in scatter_points])
        self.add(scatter)

        play_between(
            30.6,
            32.6,
            FadeIn(grid),
            FadeIn(main_arrow),
            FadeIn(main_dot),
            *[FadeOut(dot, shift=center - dot.get_center()) for dot in scatter],
        )
        self.remove(scatter)

        play_between(32.6, 33.75, length.animate.set_value(3.0))
        play_between(33.75, 34.9, length.animate.set_value(2.2))

        angle_arc = Arc(
            radius=0.8,
            start_angle=0,
            angle=PI / 4,
            arc_center=center,
            color=WHITE,
            stroke_width=3,
        )
        play_between(34.9, 35.8, FadeIn(angle_arc))
        play_between(
            35.8,
            37.7,
            main_angle.animate.set_value(PI / 4 + TAU),
            FadeOut(angle_arc),
            rate_func=linear,
        )

        main_circle = Circle(radius=2.2, color=GREY_B, stroke_width=2).move_to(center)
        play_between(
            37.7,
            39.4,
            main_angle.animate.set_value(PI / 4 + 2 * TAU),
            Create(main_circle),
            rate_func=linear,
        )
        wait_until(41.2)

        play_between(
            41.2,
            43.2,
            second_offset.animate.set_value(1),
            FadeIn(second_arrow),
            FadeIn(second_dot),
        )
        wait_until(44.8)

        one_label = Text("1", font="DejaVu Sans", font_size=40, color=YELLOW).move_to(
            LEFT * 3 + UP * 2.5
        )
        three_label = Text("3", font="DejaVu Sans", font_size=40, color=GREEN).move_to(
            RIGHT * 3 + UP * 2.5
        )
        play_between(44.8, 45.0, FadeIn(one_label), FadeIn(three_label))
        play_between(
            45.0,
            46.2,
            main_angle.animate.set_value(PI / 4 + 3 * TAU),
            second_angle.animate.set_value(-PI / 3 + 3 * TAU),
            rate_func=linear,
        )

        countdown_ring = Circle(radius=3.2, color=WHITE, stroke_width=3).move_to(center)
        play_between(
            46.2,
            47.2,
            FadeOut(one_label),
            FadeOut(three_label),
            Create(countdown_ring),
            rate_func=linear,
        )
        play_between(47.2, 47.5, FadeOut(countdown_ring))

        def epicycle_point(time, second_frequency):
            main_phase = PI / 4 + TAU * time
            second_phase = -PI / 3 + TAU * second_frequency * time
            return (
                center
                + 2.2 * np.array([np.cos(main_phase), np.sin(main_phase), 0])
                + 0.9 * np.array([np.cos(second_phase), np.sin(second_phase), 0])
            )

        positive_path = ParametricFunction(
            lambda time: epicycle_point(time, 3),
            t_range=[0, 1],
            color="#FFD166",
            stroke_width=4,
            fill_opacity=0,
        )
        play_between(
            47.5,
            49.2,
            main_angle.animate.set_value(PI / 4 + 4 * TAU),
            second_angle.animate.set_value(-PI / 3 + 6 * TAU),
            Create(positive_path),
            rate_func=linear,
        )
        play_between(49.2, 50.4, positive_path.animate.set_stroke(opacity=0.18))
        wait_until(51.3)

        negative_path = ParametricFunction(
            lambda time: epicycle_point(time, -3),
            t_range=[0, 1],
            color=GREEN,
            stroke_width=4,
            fill_opacity=0,
        )
        play_between(
            51.3,
            52.9,
            main_angle.animate.set_value(PI / 4 + 5 * TAU),
            second_angle.animate.set_value(-PI / 3 + 3 * TAU),
            FadeOut(positive_path),
            Create(negative_path),
            rate_func=linear,
        )

        plus_label = Text("+", font="DejaVu Sans", font_size=48, color=GREEN).move_to(
            LEFT * 3 + UP * 2.5
        )
        minus_label = Text("−", font="DejaVu Sans", font_size=48, color=RED).move_to(
            RIGHT * 3 + UP * 2.5
        )
        play_between(
            52.9,
            53.4,
            FadeIn(plus_label),
            FadeIn(minus_label),
            FadeOut(main_circle),
        )
        play_between(
            53.4,
            56.8,
            main_angle.animate.set_value(PI / 4 + 7 * TAU),
            second_angle.animate.set_value(-PI / 3 - 3 * TAU),
            rate_func=linear,
        )
        play_between(56.8, 57.4, FadeOut(plus_label), FadeOut(minus_label), FadeOut(negative_path))

        for mob in [main_arrow, main_dot, second_arrow, second_dot]:
            mob.clear_updaters()
        play_between(
            57.4,
            58.2,
            FadeOut(main_arrow),
            FadeOut(main_dot),
            FadeOut(second_arrow),
            FadeOut(second_dot),
            FadeOut(grid),
        )

        earth = Circle(radius=0.55, color=BLUE, fill_opacity=0.8, stroke_width=2).move_to(center)
        orbit = Circle(radius=2.8, color=GREY_B, stroke_width=2).move_to(center)
        orbit_angle = ValueTracker(0)

        def orbit_center():
            angle = orbit_angle.get_value()
            return center + 2.8 * np.array([np.cos(angle), np.sin(angle), 0])

        planet = always_redraw(lambda: Dot(orbit_center(), color=YELLOW, radius=0.09))
        play_between(58.2, 59.4, FadeIn(earth), Create(orbit), FadeIn(planet))
        date_label = Text(
            "Ptolémée, vers 150 apr. J.-C.", font="DejaVu Sans", font_size=32
        ).to_edge(DOWN)
        play_between(59.4, 60.0, FadeIn(date_label))
        play_between(60.0, 61.7, orbit_angle.animate.set_value(TAU), rate_func=linear)

        epicycle_angle = ValueTracker(0)
        small_circle = always_redraw(
            lambda: Circle(radius=0.7, color=GREEN, stroke_width=2).move_to(orbit_center())
        )
        small_planet = always_redraw(
            lambda: Dot(
                orbit_center()
                + 0.7
                * np.array(
                    [np.cos(epicycle_angle.get_value()), np.sin(epicycle_angle.get_value()), 0]
                ),
                color=GREEN,
                radius=0.07,
            )
        )
        play_between(
            61.7,
            62.2,
            FadeOut(date_label),
            FadeIn(small_circle),
            FadeIn(small_planet),
        )
        play_between(
            62.2,
            64.3,
            orbit_angle.animate.set_value(TAU + PI / 2),
            epicycle_angle.animate.set_value(6 * TAU),
            rate_func=linear,
        )
        epicycles_label = Text("Épicycles", font="DejaVu Sans", font_size=40, color=YELLOW).to_edge(
            UP
        )
        play_between(64.3, 65.0, Write(epicycles_label))
        wait_until(65.6)

        for mob in [planet, small_circle, small_planet]:
            mob.clear_updaters()
        play_between(
            65.6,
            66.2,
            FadeOut(earth),
            FadeOut(orbit),
            FadeOut(planet),
            FadeOut(small_circle),
            FadeOut(small_planet),
            FadeOut(epicycles_label),
        )

        star_points = [
            LEFT * 4 + DOWN * 1.2,
            LEFT * 2 + UP,
            LEFT * 0.5 - UP * 0.8,
            RIGHT * 1.5 + UP * 1.4,
            RIGHT * 3.5 + DOWN * 0.6,
        ]
        stars = VGroup(*[Dot(point, color=WHITE, radius=0.07) for point in star_points])
        sky_curve = VMobject().set_points_smoothly(star_points)
        sky_curve.set_stroke(color="#FFD166", width=4)
        play_between(66.2, 67.0, FadeIn(stars))
        play_between(67.0, 68.7, Create(sky_curve))

        def dots_from_path(path, count):
            return [
                Dot(path.point_from_proportion(index / (count - 1)), color=WHITE, radius=0.055)
                for index in range(count)
            ]

        house = Polygon(
            LEFT * 3 + DOWN * 1.2,
            LEFT * 3 + UP * 0.4,
            LEFT * 2 + UP * 1.4,
            LEFT + UP * 0.4,
            LEFT + DOWN * 1.2,
        )
        fish_body = Ellipse(width=4, height=2).move_to(LEFT * 1.5)
        fish_tail = Polygon(RIGHT * 0.5 + UP * 0.8, RIGHT * 1.5, RIGHT * 0.5 - UP * 0.8)
        star_vertices = []
        for index in range(10):
            angle = PI / 2 + index * PI / 5
            radius = 1.5 if index % 2 == 0 else 0.65
            star_vertices.append(
                RIGHT * 3 + radius * np.array([np.cos(angle), np.sin(angle), 0])
            )
        star = Polygon(*star_vertices)

        house_dots = VGroup(*dots_from_path(house, 36))
        fish_dots = VGroup(*dots_from_path(fish_body, 28), *dots_from_path(fish_tail, 8))
        star_dots = VGroup(*dots_from_path(star, 36))
        play_between(
            68.7,
            69.2,
            FadeOut(sky_curve),
            FadeOut(stars),
            FadeIn(house_dots),
        )
        play_between(69.2, 70.4, Transform(house_dots, fish_dots))
        play_between(70.4, 71.6, Transform(house_dots, star_dots))
        wait_until(71.9)

        assert abs(clock - 41.3) < 0.01
