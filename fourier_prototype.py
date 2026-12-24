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

        title = Text("Des flèches qui tournent", font="DejaVu Sans", font_size=36)
        title.to_edge(UP)

        center = np.array([0, 0.2, 0])
        radius1 = 2.2
        radius2 = 0.9
        angle1 = ValueTracker(0)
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

        label_length = Text("longueur", font="DejaVu Sans", font_size=28, color=YELLOW)
        label_angle = Text("angle de départ", font="DejaVu Sans", font_size=28, color=YELLOW)
        label_speed = Text("vitesse", font="DejaVu Sans", font_size=28, color=YELLOW)
        param_labels = VGroup(label_length, label_angle, label_speed).arrange(
            RIGHT, buff=0.8
        )
        param_labels.to_edge(DOWN).shift(UP * 0.7)

        label_two = Text(
            "2e flèche : plus courte, 3× plus rapide",
            font="DejaVu Sans",
            font_size=30,
            color=GREEN,
        )
        label_two.to_edge(DOWN).shift(UP * 0.7)

        question = Text("Tu peux deviner la forme ?", font="DejaVu Sans", font_size=32)
        question.to_edge(DOWN).shift(UP * 0.7)

        reverse_path = ParametricFunction(
            lambda t: center
            + radius1 * np.array([np.cos(t), -np.sin(t), 0])
            + radius2 * np.array([np.cos(3 * t), -np.sin(3 * t), 0]),
            t_range=[0, TAU],
            color=GREEN,
            stroke_width=3,
        )

        pos_label = Text(
            "vitesse positive : sens direct",
            font="DejaVu Sans",
            font_size=30,
            color=GREEN,
        )
        pos_label.to_edge(DOWN).shift(UP * 0.7)
        neg_label = Text(
            "vitesse négative : sens inverse",
            font="DejaVu Sans",
            font_size=30,
            color=RED,
        )
        neg_label.to_edge(DOWN).shift(UP * 0.7)

        history_title = Text(
            "Ptolémée, vers 150 apr. J.-C.", font="DejaVu Sans", font_size=36
        )
        history_title.move_to(UP * 0.5)
        epicycles = Text("épicycles", font="DejaVu Sans", font_size=52, color=YELLOW)
        epicycles.move_to(DOWN * 0.5)
        adjust_label = Text(
            "Ajuster les cercles pour coller au ciel",
            font="DejaVu Sans",
            font_size=32,
        )
        adjust_label.move_to(DOWN * 0.5)
        recipe_label = Text(
            "Une recette pour tout dessin ?", font="DejaVu Sans", font_size=36
        )
        recipe_label.move_to(DOWN * 0.5)

        play_between(0.0, 0.8, Write(title))
        play_between(0.8, 1.56, FadeIn(arrow1), FadeIn(tip1))
        wait_until(2.61)
        play_between(2.61, 3.4, Write(label_length))
        play_between(4.93, 5.7, Write(label_angle))
        play_between(5.83, 6.6, Write(label_speed))
        play_between(
            7.67,
            10.35,
            angle1.animate.set_value(TAU),
            Create(circle1),
            rate_func=linear,
        )
        play_between(11.25, 11.75, FadeOut(param_labels))
        play_between(11.75, 12.5, FadeIn(arrow2), FadeIn(tip2), Write(label_two))
        play_between(
            12.5,
            15.75,
            angle1.animate.set_value(2 * TAU),
            angle2.animate.set_value(3 * TAU),
            rate_func=linear,
        )
        play_between(16.17, 16.6, FadeOut(label_two))
        play_between(16.6, 17.2, Write(question))
        wait_until(18.45)
        play_between(18.45, 19.19, FadeOut(question))
        play_between(
            19.19,
            22.47,
            angle1.animate.set_value(TAU),
            angle2.animate.set_value(0),
            Create(reverse_path),
            rate_func=linear,
        )
        play_between(22.93, 23.6, Write(pos_label))
        play_between(24.5, 25.0, FadeOut(pos_label))
        play_between(25.0, 25.7, Write(neg_label))
        wait_until(27.41)
        play_between(27.41, 28.41, *[FadeOut(m) for m in self.mobjects])
        play_between(28.41, 29.3, Write(history_title))
        wait_until(31.0)
        play_between(31.0, 32.0, Write(epicycles))
        wait_until(35.65)
        play_between(35.65, 36.1, FadeOut(epicycles))
        play_between(36.1, 37.0, Write(adjust_label))
        wait_until(38.67)
        play_between(38.67, 39.1, FadeOut(adjust_label))
        play_between(39.1, 39.8, Write(recipe_label))
        wait_until(40.0)

        assert abs(clock - 40.0) < 0.01
