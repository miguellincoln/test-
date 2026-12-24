import numpy as np
from manim import *


class AccrochePrototype(MovingCameraScene):
    def construct(self):
        frame_rate = 30
        clock_frame = 0

        def target_frame(target):
            return round(target * frame_rate)

        def wait_until(target):
            nonlocal clock_frame
            frame = target_frame(target)
            if frame > clock_frame:
                frames = frame - clock_frame
                self.play(Wait(run_time=(frames - 0.001) / frame_rate, frozen_frame=False))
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

        waypoints = [
            ORIGIN,
            LEFT * 0.9 + UP * 0.25,
            LEFT * 1.5 + UP * 0.9,
            LEFT * 0.8 + UP * 1.35,
            LEFT * 0.25 + UP * 0.75,
            LEFT * 0.75 + UP * 0.15,
            LEFT * 1.25 + UP * 0.65,
            LEFT * 0.45 + UP * 1.1,
            RIGHT * 0.8 + UP * 0.65,
            RIGHT * 1.8 + UP * 0.1,
            RIGHT * 1.25 - UP * 0.65,
            RIGHT * 0.55 - UP * 0.25,
            RIGHT * 0.95 + UP * 0.45,
            RIGHT * 2.4 + UP * 0.8,
        ]
        padded_points = [waypoints[0], *waypoints, waypoints[-1]]

        def path_point(proportion):
            proportion = np.clip(proportion, 0, 1)
            segment_count = len(waypoints) - 1
            scaled = proportion * segment_count
            index = min(int(scaled), segment_count - 1)
            local = scaled - index
            p0, p1, p2, p3 = padded_points[index : index + 4]
            return 0.5 * (
                2 * p1
                + (-p0 + p2) * local
                + (2 * p0 - 5 * p1 + 4 * p2 - p3) * local**2
                + (-p0 + 3 * p1 - 3 * p2 + p3) * local**3
            )

        progress = ValueTracker(0)
        point = Dot(ORIGIN, color=YELLOW, radius=0.09)
        point.add_updater(lambda mob: mob.move_to(path_point(progress.get_value())))
        halo = Circle(radius=0.18, color=YELLOW, stroke_width=3).move_to(ORIGIN)
        trail = VMobject(stroke_color=YELLOW, stroke_width=4, fill_opacity=0)

        def update_trail(mob):
            current = progress.get_value()
            sample_count = max(2, int(np.ceil(current * 400)))
            samples = np.linspace(0, current, sample_count)
            mob.set_points_as_corners([path_point(sample) for sample in samples])

        trail.add_updater(update_trail)

        base_frame_width = 10.0
        self.camera.frame.set_width(base_frame_width)
        self.camera.frame.move_to(ORIGIN)

        play_between(0.0, 0.6, FadeIn(point), Create(halo))
        play_between(
            0.6,
            1.6,
            halo.animate.scale(2.8).set_opacity(0),
            rate_func=rush_from,
        )

        self.add(trail)
        play_between(1.6, 2.6, progress.animate.set_value(0.25))
        wait_until(2.9)
        play_between(2.9, 4.0, progress.animate.set_value(0.58))
        wait_until(4.3)
        play_between(4.3, 5.4, progress.animate.set_value(0.82))

        def follow_point(frame):
            frame.move_to(path_point(progress.get_value()))

        self.camera.frame.add_updater(follow_point)
        play_between(
            5.4,
            7.4,
            progress.animate.set_value(1),
            self.camera.frame.animate.set_width(base_frame_width * 0.4),
        )
        self.camera.frame.remove_updater(follow_point)
        self.camera.frame.move_to(path_point(1))

        trail.remove_updater(update_trail)
        play_between(7.4, 8.4, FadeOut(trail))
        wait_until(9.8)

        p0 = ORIGIN
        p1 = path_point(1)
        p2 = p1 + np.array([-0.9, 1.1, 0])
        p3 = p2 + np.array([-1.2, -0.4, 0])
        p4 = p3 + np.array([0.4, -1.0, 0])
        chain_points = [p0, p1, p2, p3, p4]
        arrow_colors = [YELLOW, GREEN, BLUE, RED]
        arrows = [
            Arrow(chain_points[index], chain_points[index + 1], buff=0, color=color, stroke_width=5)
            for index, color in enumerate(arrow_colors)
        ]

        play_between(
            9.8,
            11.7,
            GrowArrow(arrows[0]),
            self.camera.frame.animate.set_width(base_frame_width * 0.8).move_to(ORIGIN),
        )
        play_between(
            11.7,
            12.8,
            GrowArrow(arrows[1]),
            self.camera.frame.animate.set_width(base_frame_width * 1.05).move_to(RIGHT * 0.8 + UP * 0.5),
        )
        play_between(
            12.8,
            13.9,
            GrowArrow(arrows[2]),
            self.camera.frame.animate.set_width(base_frame_width * 1.15).move_to(RIGHT * 0.6 + UP * 0.6),
        )
        play_between(
            13.9,
            15.2,
            GrowArrow(arrows[3]),
            self.camera.frame.animate.set_width(base_frame_width * 1.2).move_to(RIGHT * 0.5 + UP * 0.5),
        )

        circles = [
            Circle(
                radius=np.linalg.norm(chain_points[index + 1] - chain_points[index]),
                color=color,
                stroke_width=2,
                fill_opacity=0,
            )
            .move_to(chain_points[index])
            .set_stroke(opacity=0.65)
            for index, color in enumerate(arrow_colors)
        ]
        circle_times = [(15.2, 16.2), (16.2, 17.2), (17.2, 18.2), (18.2, 19.2)]
        for circle, (start, end) in zip(circles, circle_times):
            play_between(start, end, Create(circle))

        play_between(
            19.2,
            20.4,
            FadeOut(VGroup(*arrows)),
            FadeOut(point),
        )
        wait_until(22.8)

        lengths = [np.linalg.norm(chain_points[index + 1] - chain_points[index]) for index in range(4)]
        phases = [
            np.arctan2(chain_points[index + 1][1] - chain_points[index][1], chain_points[index + 1][0] - chain_points[index][0])
            for index in range(4)
        ]
        frequencies = [1, -2, 3, -2]

        def epicycle_point(time):
            result = p0.copy()
            for length, phase, frequency in zip(lengths, phases, frequencies):
                angle = phase + TAU * frequency * time
                result += length * np.array([np.cos(angle), np.sin(angle), 0])
            return result

        gold_path = ParametricFunction(
            epicycle_point,
            t_range=[0, 1],
            color="#FFD166",
            stroke_width=5,
        )
        play_between(
            22.8,
            23.6,
            self.camera.frame.animate.set_width(15.5).move_to(ORIGIN),
        )
        play_between(23.6, 26.2, Create(gold_path), rate_func=linear)

        floating_circles = [
            Circle(radius=1.8, color=GREY_B, stroke_width=2).move_to(LEFT * 3 + UP),
            Circle(radius=0.9, color=GREY_B, stroke_width=2).move_to(RIGHT * 2 + UP * 1.5),
            Circle(radius=1.3, color=GREY_B, stroke_width=2).move_to(RIGHT * 3 - UP),
            Circle(radius=0.6, color=GREY_B, stroke_width=2).move_to(LEFT + DOWN * 1.5),
        ]
        play_between(
            26.2,
            28.8,
            FadeOut(gold_path),
            *[Transform(circle, target) for circle, target in zip(circles, floating_circles)],
        )

        question_mark = Text("?", font="DejaVu Sans", font_size=96, color=WHITE).move_to(ORIGIN)
        play_between(28.8, 29.6, GrowFromCenter(question_mark))
        wait_until(30.6)

        assert clock_frame == 918
