from manim import *


class Parabole(Scene):
    def construct(self):
        title = Text("La parabole : f(x) = x² - 1", font="DejaVu Sans", font_size=36)
        title.to_edge(UP)

        axes = Axes(
            x_range=[-3, 3, 1],
            y_range=[-2, 4, 1],
            x_length=10,
            y_length=5,
            axis_config={"color": GREY_B, "include_tip": False},
        ).shift(DOWN * 0.4)
        x_label = Text("x", font="DejaVu Sans", font_size=28).next_to(axes.x_axis, RIGHT)
        y_label = Text("y", font="DejaVu Sans", font_size=28).next_to(axes.y_axis, UP)

        curve = axes.plot(
            lambda x: x**2 - 1,
            x_range=[-2.2, 2.2],
            color=BLUE_B,
            stroke_width=5,
        )

        left_root = Dot(axes.c2p(-1, 0), color=YELLOW)
        right_root = Dot(axes.c2p(1, 0), color=YELLOW)
        left_label = Text("x = -1", font="DejaVu Sans", font_size=24, color=YELLOW)
        left_label.next_to(left_root, LEFT, buff=0.25)
        right_label = Text("x = 1", font="DejaVu Sans", font_size=24, color=YELLOW)
        right_label.next_to(right_root, RIGHT, buff=0.25)

        vertex = Dot(axes.c2p(0, -1), color=RED)
        vertex_label = Text("Sommet (0, -1)", font="DejaVu Sans", font_size=24, color=RED)
        vertex_label.next_to(vertex, DOWN, buff=0.25).shift(RIGHT * 2)

        self.play(Write(title))
        self.play(Create(axes), Write(x_label), Write(y_label))
        self.play(Create(curve), run_time=3)
        self.play(FadeIn(left_root), FadeIn(right_root))
        self.play(Write(left_label), Write(right_label))
        self.play(FadeIn(vertex), Write(vertex_label))

        moving_dot = Dot(color=WHITE)
        moving_dot.move_to(curve.point_from_proportion(0))
        self.add(moving_dot)
        self.play(MoveAlongPath(moving_dot, curve, run_time=4, rate_func=linear))
        self.wait(1)
