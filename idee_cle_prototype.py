import numpy as np
from manim import *


class IdeeClePrototype(Scene):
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

        # === Segment 1: 0.0–1.4 — Voici ton dessin | Tracé fermé ===
        t_params = np.linspace(0, TAU, 200)
        rx = 1.5 + 0.3 * np.sin(3 * t_params) + 0.1 * np.cos(5 * t_params)
        ry = 2.0 + 0.2 * np.cos(2 * t_params) + 0.15 * np.sin(4 * t_params)
        drawing_points = [
            np.array([rx[i] * np.cos(t_params[i]), ry[i] * np.sin(t_params[i]), 0])
            for i in range(len(t_params))
        ]
        drawing = VMobject()
        drawing.set_points_as_corners(drawing_points)
        drawing.set_stroke(WHITE, width=3)
        drawing.set_fill(WHITE, opacity=0.1)

        play_between(0.0, 1.4, Create(drawing), rate_func=linear)

        # === Segment 2: 1.4–5.6 — Une seconde | Le point fait un tour, chrono 0 à 1 ===
        track = ValueTracker(0)
        num_points = len(drawing_points)
        chrono_text = always_redraw(
            lambda: MathTex(
                f"{track.get_value():.1f}", font_size=48, color=YELLOW
            ).to_corner(UR)
        )
        moving_dot = always_redraw(
            lambda: Dot(
                drawing_points[min(int(track.get_value() * num_points), num_points - 1)],
                color=YELLOW,
                radius=0.1,
            )
        )
        self.add(chrono_text, moving_dot)
        play_between(1.4, 5.6, track.animate.set_value(1.0), rate_func=linear)
        self.remove(chrono_text, moving_dot)

        # === Segment 3: 5.6–9.3 — Des dizaines de flèches | Elles envahissent l'écran ===
        np.random.seed(42)
        many_arrows = VGroup()
        for _ in range(30):
            start = np.random.uniform(-4, 4, 3)
            start[2] = 0
            angle = np.random.uniform(0, TAU)
            length = np.random.uniform(0.5, 1.5)
            end = start + length * np.array([np.cos(angle), np.sin(angle), 0])
            color = np.random.choice([RED, BLUE, GREEN, YELLOW, WHITE])
            arrow = Arrow(start, end, buff=0, color=color, stroke_width=2)
            many_arrows.add(arrow)

        play_between(5.6, 7.0, LaggedStart(*[FadeIn(a) for a in many_arrows], lag_ratio=0.05))
        play_between(7.0, 9.3, many_arrows.animate.shift(UP * 0.5).set_opacity(0.7))

        # === Segment 4: 9.3–11.1 — En isoler une ? | Une loupe balaie ===
        magnifier = Circle(radius=0.8, color=YELLOW, stroke_width=4)
        magnifier_handle = Line(ORIGIN, RIGHT * 0.6 + DOWN * 0.6, color=YELLOW, stroke_width=4)
        magnifier_group = VGroup(magnifier, magnifier_handle)
        magnifier_group.move_to(LEFT * 3)

        self.add(magnifier_group)
        play_between(9.3, 11.1, magnifier_group.animate.move_to(RIGHT * 3), rate_func=linear)
        self.remove(magnifier_group)
        # Clean up for next segment
        self.remove(many_arrows, drawing)

        # === Segment 5: 11.1–15.9 — Celle qui ne tourne pas | Flèche fixe en jaune, « c₀ » ===
        c0_arrow = Arrow(ORIGIN, RIGHT * 1.5, buff=0, color=YELLOW, stroke_width=6)
        c0_label = MathTex("c_0", font_size=72, color=YELLOW).next_to(c0_arrow, UP, buff=0.3)

        play_between(11.1, 12.3, GrowArrow(c0_arrow))
        play_between(13.9, 14.5, Write(c0_label))
        wait_until(15.9)

        # === Segment 6: 15.9–18.6 — Nombre entier de tours | Compteurs 1, −1, 2 ===
        counter_text = MathTex("1", font_size=64, color=GREEN).to_corner(UL)
        self.add(counter_text)
        play_between(15.9, 16.4, counter_text.animate.become(
            MathTex("-1", font_size=64, color=RED).to_corner(UL)))
        play_between(16.4, 16.9, counter_text.animate.become(
            MathTex("2", font_size=64, color=BLUE).to_corner(UL)))
        play_between(16.9, 18.6, FadeOut(counter_text))

        # === Segment 7: 18.6–23.6 — La moyenne ? | 12 copies d'une flèche tournante ===
        copies = VGroup()
        copy_radius = 1.2
        for i in range(12):
            angle = i * TAU / 12
            center = copy_radius * np.array([np.cos(angle), np.sin(angle), 0])
            copy_arrow = Arrow(
                center,
                center + 0.6 * np.array([np.cos(angle + PI/2), np.sin(angle + PI/2), 0]),
                buff=0,
                color=WHITE,
                stroke_width=3,
            )
            copies.add(copy_arrow)

        play_between(18.6, 19.8, LaggedStart(*[FadeIn(c) for c in copies], lag_ratio=0.1))
        copies_group = VGroup(*copies)
        play_between(19.8, 23.6, Rotate(copies_group, angle=TAU * 2, about_point=ORIGIN), rate_func=linear)

        # === Segment 8: 23.6–24.4 — Rien | Les copies se referment, « 0 » ===
        zero_text = MathTex("0", font_size=96, color=WHITE)
        play_between(23.6, 24.4, FadeOut(copies), Write(zero_text))

        # === Segment 9: 24.4–29.6 — Gauche, droite, haut, bas | Les paires opposées s'annulent ===
        pair_arrows = VGroup()
        directions = [LEFT, RIGHT, UP, DOWN]
        for d in directions:
            arr = Arrow(ORIGIN, d * 1.5, buff=0, color=WHITE, stroke_width=4)
            pair_arrows.add(arr)
        play_between(24.4, 25.0, LaggedStart(*[FadeIn(a) for a in pair_arrows], lag_ratio=0.2))
        play_between(25.0, 26.2, FadeOut(pair_arrows[0]), FadeOut(pair_arrows[1]))
        play_between(26.2, 27.4, FadeOut(pair_arrows[2]), FadeOut(pair_arrows[3]))
        play_between(27.4, 29.6, FadeOut(zero_text))

        # === Segment 10: 29.6–33.6 — N'a pas bougé | La fixe survit ===
        play_between(29.6, 30.5, Indicate(c0_arrow, color=YELLOW, scale_factor=1.5))
        play_between(30.5, 33.6, c0_arrow.animate.set_stroke(width=8))

        # === Segment 11: 33.6–37.9 — Son centre | Le dessin se contracte ===
        contracting = Circle(radius=1.5, color=WHITE, stroke_width=3).move_to(ORIGIN)
        self.add(contracting)
        play_between(33.6, 37.5, contracting.animate.scale(0.1), rate_func=rush_into)
        self.remove(contracting)
        wait_until(37.9)

        # === Segment 12: 37.9–45.8 — Flèche n° 3 | Elle s'annule, gel total ===
        arrow3 = Arrow(ORIGIN, UP * 1.2 + RIGHT * 0.8, buff=0, color=RED, stroke_width=6)
        arrow3_label = MathTex("n=3", font_size=48, color=RED).next_to(arrow3, UP, buff=0.2)
        play_between(37.9, 39.5, GrowArrow(arrow3), Write(arrow3_label))
        play_between(39.5, 42.0, Rotate(arrow3, angle=TAU, about_point=ORIGIN), rate_func=linear)
        play_between(42.0, 43.5, FadeOut(arrow3), FadeOut(arrow3_label))
        wait_until(45.8)

        # === Segment 13: 45.8–49.8 — Comment l'arrêter ? | Gros plan, compteur « 3 tours » ===
        arrow3_back = Arrow(ORIGIN, UP * 1.2 + RIGHT * 0.8, buff=0, color=RED, stroke_width=6)
        tours_counter = Text("3 tours", font_size=64, color=YELLOW).to_corner(UR)
        play_between(45.8, 46.5, GrowArrow(arrow3_back), Write(tours_counter))
        play_between(46.5, 49.8, Rotate(arrow3_back, angle=TAU * 3, about_point=ORIGIN), rate_func=linear)
        self.remove(arrow3_back, tours_counter)

        # === Segment 14: 49.8–52.9 — Tourner tout le dessin | La grille tourne à −3 ===
        grid = NumberPlane(background_line_style={"stroke_color": GREY, "stroke_width": 1})
        self.add(grid)
        play_between(49.8, 52.9, Rotate(grid, angle=-TAU * 3, about_point=ORIGIN), rate_func=linear)
        self.remove(grid)

        # === Segment 15: 52.9–56.4 — Immobile | La flèche 3 se fige et brille ===
        arrow3_frozen = Arrow(ORIGIN, UP * 1.2 + RIGHT * 0.8, buff=0, color=RED, stroke_width=8)
        self.add(arrow3_frozen)
        play_between(52.9, 56.4, Indicate(arrow3_frozen, color=YELLOW, scale_factor=1.3))
        self.remove(arrow3_frozen)

        # === Segment 16: 56.4–59.7 — Les autres tournent | La flèche c₀ se met à tourner ===
        c0_track = ValueTracker(0)
        c0_rotating = always_redraw(
            lambda: Arrow(
                ORIGIN,
                1.5 * np.array([
                    np.cos(TAU * c0_track.get_value()),
                    np.sin(TAU * c0_track.get_value()),
                    0
                ]),
                buff=0,
                color=YELLOW,
                stroke_width=6,
            )
        )
        self.add(c0_rotating)
        play_between(56.4, 59.7, c0_track.animate.set_value(3), rate_func=linear)
        self.remove(c0_rotating)

        # === Segment 17: 59.7–61.5 — La moyenne | Tout s'effondre sauf la 3 ===
        arrow3_final = Arrow(ORIGIN, UP * 1.2 + RIGHT * 0.8, buff=0, color=RED, stroke_width=8)
        play_between(59.7, 61.5, FadeIn(arrow3_final), Indicate(arrow3_final, color=YELLOW))

        # === Segment 18: 61.5–64.4 — La formule | L'intégrale s'assemble ===
        formula = MathTex(
            "c_n = \\frac{1}{T} \\int_0^T f(t) e^{-2\\pi i n t / T} dt",
            font_size=48,
        )
        play_between(61.5, 63.5, Write(formula))
        wait_until(64.4)

        # === Segment 19: 64.4–67.7 — À l'envers, moyenne | Deux accolades ===
        brace1 = Brace(formula[0:6], DOWN, color=YELLOW)
        brace1_text = Text("moyenne", font_size=36, color=YELLOW).next_to(brace1, DOWN)
        brace2 = Brace(formula[6:], UP, color=GREEN)
        brace2_text = Text("à l'envers", font_size=36, color=GREEN).next_to(brace2, UP)
        play_between(64.4, 65.5, GrowFromCenter(brace1), Write(brace1_text))
        play_between(65.5, 67.7, GrowFromCenter(brace2), Write(brace2_text))

        # === Segment 20: 67.7–71.0 — Change n | n défile, la flèche change ===
        n_tracker = ValueTracker(0)
        n_text = always_redraw(
            lambda: MathTex(f"n={int(n_tracker.get_value())}", font_size=48, color=WHITE).to_corner(DL)
        )
        arrow_angle_track = ValueTracker(0)
        changing_arrow = always_redraw(
            lambda: Arrow(
                ORIGIN,
                (1.0 + 0.3 * np.sin(TAU * n_tracker.get_value())) * np.array([
                    np.cos(arrow_angle_track.get_value()),
                    np.sin(arrow_angle_track.get_value()),
                    0
                ]),
                buff=0,
                color=RED,
                stroke_width=6,
            )
        )
        self.remove(formula, brace1, brace1_text, brace2, brace2_text, arrow3_final)
        self.add(n_text, changing_arrow)
        play_between(67.7, 71.0,
                     n_tracker.animate.set_value(5),
                     arrow_angle_track.animate.set_value(TAU * 5),
                     rate_func=linear)

        wait_until(71.0)

        assert abs(clock - 71.0) < 0.01
