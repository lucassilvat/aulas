from contextlib import nullcontext
from pathlib import Path
import os

from manim import *
from manim_slides import Slide
import numpy as np


os.environ.setdefault("XDG_CACHE_HOME", str(Path(__file__).resolve().parent / ".cache"))

try:
    from manim_fonts import RegisterFont
except Exception:
    RegisterFont = None


class SomaDeVetoresIntro(Slide):
    # Blackboard/chalk palette
    BOARD_BASE = "#0D120E"
    BOARD_TINT = "#141C15"
    CHALK_RESIDUE = "#B4C2B5"
    TITLE_COLOR = "#E6E1D8"      # grayish white
    SUBTITLE_COLOR = "#B58A22"   # dark yellow
    CHALK_WHITE = "#EDE8DD"
    VEC_A_COLOR = "#7ED4FF"
    VEC_B_COLOR = "#FF9C9C"
    RESULT_COLOR = "#FFE58A"
    PANEL_STROKE = "#8A9389"
    PANEL_FILL = "#101711"
    RULE_TEXT_COLOR = "#EDE8DD"
    ARROW_TIP_LENGTH = 0.22

    def _blackboard_background(self):
        board = Rectangle(
            width=config.frame_width * 1.1,
            height=config.frame_height * 1.1,
            fill_color=self.BOARD_BASE,
            fill_opacity=1.0,
            stroke_width=0,
        )
        tint = Rectangle(
            width=config.frame_width * 1.1,
            height=config.frame_height * 1.1,
            fill_color=self.BOARD_TINT,
            fill_opacity=0.18,
            stroke_width=0,
        )

        rng = np.random.default_rng(17)
        residue = VGroup()
        for _ in range(180):
            x = rng.uniform(-config.frame_width / 2, config.frame_width / 2)
            y = rng.uniform(-config.frame_height / 2, config.frame_height / 2)
            radius = rng.uniform(0.01, 0.05)
            dot = Dot(
                point=np.array([x, y, 0]),
                radius=radius,
                color=self.CHALK_RESIDUE,
                fill_opacity=rng.uniform(0.02, 0.08),
                stroke_width=0,
            )
            residue.add(dot)

        smudges = VGroup()
        for _ in range(24):
            x = rng.uniform(-6.3, 6.3)
            y = rng.uniform(-3.3, 3.3)
            length = rng.uniform(1.1, 2.9)
            angle = rng.uniform(-PI / 7, PI / 7)
            line = Line(
                LEFT * length / 2,
                RIGHT * length / 2,
                stroke_color=self.CHALK_RESIDUE,
                stroke_width=rng.uniform(1.0, 2.8),
                stroke_opacity=rng.uniform(0.04, 0.12),
            ).rotate(angle)
            line.move_to([x, y, 0])
            smudges.add(line)

        return VGroup(board, tint, residue, smudges)

    def _person_icon(self, scale_factor=0.42):
        head = Circle(radius=0.16, stroke_width=3, color=self.CHALK_WHITE)
        body = Line(DOWN * 0.02, DOWN * 0.46, stroke_width=3, color=self.CHALK_WHITE)
        arm_left = Line(LEFT * 0.25 + DOWN * 0.18, DOWN * 0.28, stroke_width=3, color=self.CHALK_WHITE)
        arm_right = Line(DOWN * 0.28, RIGHT * 0.25 + DOWN * 0.18, stroke_width=3, color=self.CHALK_WHITE)
        leg_left = Line(DOWN * 0.46, LEFT * 0.2 + DOWN * 0.74, stroke_width=3, color=self.CHALK_WHITE)
        leg_right = Line(DOWN * 0.46, RIGHT * 0.2 + DOWN * 0.74, stroke_width=3, color=self.CHALK_WHITE)
        person = VGroup(head, body, arm_left, arm_right, leg_left, leg_right)
        person.scale(scale_factor)
        return person

    def _vector_arrow(self, start, end, color, stroke_width=7):
        return Arrow(
            start,
            end,
            buff=0,
            stroke_width=stroke_width,
            color=color,
            tip_length=self.ARROW_TIP_LENGTH,
            max_tip_length_to_length_ratio=1.0,
        )

    def _build_intro_slide(self, font_name):
        title = Text(
            "Soma de Vetores",
            font=font_name,
            weight=BOLD,
            color=self.TITLE_COLOR,
            font_size=68,
        ).to_edge(UP, buff=0.45)

        subtitle = Text(
            "Prof. Lucas Teixeira",
            font=font_name,
            color=self.SUBTITLE_COLOR,
            font_size=42,
        ).next_to(title, DOWN, buff=0.08)

        self.play(Write(title), FadeIn(subtitle, shift=0.12 * DOWN), run_time=1.8)
        self.next_slide()

        # Centered displacement example, below title/subtitle.
        A = np.array([-2.4, -1.8, 0.0])
        B = np.array([1.1, -1.8, 0.0])
        C = np.array([1.1, 1.1, 0.0])

        label_A = Text("A", font=font_name, color=self.CHALK_WHITE, font_size=33).next_to(A, DOWN, buff=0.2)
        label_B = Text("B", font=font_name, color=self.CHALK_WHITE, font_size=33).next_to(B, DOWN, buff=0.2)
        label_C = Text("C", font=font_name, color=self.CHALK_WHITE, font_size=33).next_to(C, UP, buff=0.2)

        point_marks = VGroup(
            Dot(A, radius=0.05, color=self.CHALK_WHITE),
            Dot(B, radius=0.05, color=self.CHALK_WHITE),
            Dot(C, radius=0.05, color=self.CHALK_WHITE),
        )

        # Keep the person on a parallel lane so it doesn't overlap point C/label C.
        person_lane_shift = RIGHT * 0.38 + UP * 0.32
        person = self._person_icon().move_to(A + person_lane_shift)

        vec_ab = self._vector_arrow(A, B, color=self.VEC_A_COLOR, stroke_width=6)
        vec_bc = self._vector_arrow(B, C, color=self.VEC_B_COLOR, stroke_width=6)
        vec_ac = self._vector_arrow(A, C, color=self.RESULT_COLOR, stroke_width=7)

        d1 = Text("30 m", font=font_name, color=self.VEC_A_COLOR, font_size=32).next_to(vec_ab, DOWN, buff=0.16)
        d2 = Text("40 m", font=font_name, color=self.VEC_B_COLOR, font_size=32).next_to(vec_bc, RIGHT, buff=0.16)

        ac_midpoint = (A + C) / 2
        ac_direction = C - A
        ac_normal = np.array([-ac_direction[1], ac_direction[0], 0.0])
        ac_normal = ac_normal / np.linalg.norm(ac_normal)
        dres = MathTex(r"\Delta \vec{S}", color=self.RESULT_COLOR, font_size=42).move_to(ac_midpoint + 0.45 * ac_normal)

        # Explicit right-angle marker at point B.
        marker_size = 0.24
        right_angle = VGroup(
            Line(
                B + LEFT * marker_size,
                B + LEFT * marker_size + UP * marker_size,
                color=self.CHALK_WHITE,
                stroke_width=4,
            ),
            Line(
                B + LEFT * marker_size + UP * marker_size,
                B + UP * marker_size,
                color=self.CHALK_WHITE,
                stroke_width=4,
            ),
        )

        self.play(FadeIn(point_marks), Write(label_A), Write(label_B), Write(label_C), FadeIn(person), run_time=1.0)
        self.next_slide()

        self.play(GrowArrow(vec_ab), FadeIn(d1), run_time=1.0)
        self.play(MoveAlongPath(person, Line(A + person_lane_shift, B + person_lane_shift)), run_time=1.0)
        self.next_slide()

        self.play(GrowArrow(vec_bc), FadeIn(d2), run_time=1.0)
        # Force a perfectly vertical trajectory from B to C.
        self.play(MoveAlongPath(person, Line(B + person_lane_shift, C + person_lane_shift)), run_time=1.0)
        self.next_slide()

        self.play(GrowArrow(vec_ac), FadeIn(dres), run_time=1.0)
        self.play(Create(right_angle), run_time=0.5)
        self.next_slide()

    def _clear_foreground(self):
        foreground = [mob for mob in self.mobjects if mob is not self.board_bg]
        if foreground:
            self.play(*[FadeOut(mob) for mob in foreground], run_time=0.7)

    def _build_polygon_method_slide(self, font_name):
        self._clear_foreground()

        title = Text(
            "Método Linha Poligonal",
            font=font_name,
            weight=BOLD,
            color=self.TITLE_COLOR,
            font_size=62,
        ).to_edge(UP, buff=0.45)

        topic = Text(
            "Regra geral",
            font=font_name,
            color=self.SUBTITLE_COLOR,
            font_size=40,
        ).next_to(title, DOWN, buff=0.18)

        panel_top = topic.get_bottom()[1] - 0.25
        panel_bottom = -3.45
        panel_height = panel_top - panel_bottom
        total_width = config.frame_width - 1.3
        gap = 0.25
        usable_width = total_width - gap
        first_w = usable_width * 0.6
        second_w = usable_width * 0.4

        group_left = -total_width / 2
        first_center_x = group_left + first_w / 2
        second_center_x = group_left + first_w + gap + second_w / 2
        center_y = (panel_top + panel_bottom) / 2

        first_panel = RoundedRectangle(
            corner_radius=0.22,
            width=first_w,
            height=panel_height,
            fill_color=self.PANEL_FILL,
            fill_opacity=0.5,
            stroke_color=self.PANEL_STROKE,
            stroke_width=2.0,
        ).move_to([first_center_x, center_y, 0])

        second_panel = RoundedRectangle(
            corner_radius=0.22,
            width=second_w,
            height=panel_height,
            fill_color=self.PANEL_FILL,
            fill_opacity=0.5,
            stroke_color=self.PANEL_STROKE,
            stroke_width=2.0,
        ).move_to([second_center_x, center_y, 0])

        topic.align_to(first_panel, LEFT)

        self.play(
            Write(title),
            FadeIn(topic, shift=0.1 * DOWN),
            FadeIn(first_panel),
            FadeIn(second_panel),
            run_time=1.2,
        )
        self.next_slide()

        a_start = np.array([-2.9, -1.25, 0.0])
        a_end = a_start + RIGHT * 3.2 + UP * 0.95
        b_end = a_end + RIGHT * 2.0 + UP * 1.8

        vec_a = self._vector_arrow(a_start, a_end, color="#31D4FF", stroke_width=7)
        vec_b = self._vector_arrow(a_end, b_end, color="#FF4FD8", stroke_width=7)
        vec_r = self._vector_arrow(a_start, b_end, color="#FFE85E", stroke_width=8)

        lab_a = MathTex(r"\vec{A}", color="#31D4FF", font_size=44).next_to(vec_a, DOWN, buff=0.12)
        lab_b = MathTex(r"\vec{B}", color="#FF4FD8", font_size=44).next_to(vec_b, RIGHT, buff=0.12)
        lab_r = MathTex(r"\vec{R}=\vec{A}+\vec{B}", color="#FFE85E", font_size=41).next_to(vec_r, UP, buff=0.12)

        vectors_group = VGroup(vec_a, vec_b, vec_r, lab_a, lab_b, lab_r)
        if vectors_group.width > first_panel.width * 0.86:
            vectors_group.scale_to_fit_width(first_panel.width * 0.86)
        if vectors_group.height > first_panel.height * 0.84:
            vectors_group.scale_to_fit_height(first_panel.height * 0.84)
        vectors_group.move_to(first_panel.get_center())

        rule_style = dict(font=font_name, color=self.RULE_TEXT_COLOR, font_size=31, line_spacing=0.86)
        rule_1 = Text("1) Desenhe o primeiro vetor", **rule_style)
        rule_2 = Text("2) Desenhe o segundo vetor\nao final do primeiro", **rule_style)
        rule_3 = Text("3) Ligue do começo do primeiro\nao final do segundo", **rule_style)

        rules = VGroup(rule_1, rule_2, rule_3).arrange(DOWN, aligned_edge=LEFT, buff=0.55)
        if rules.width > second_panel.width * 0.88:
            rules.scale_to_fit_width(second_panel.width * 0.88)
        if rules.height > second_panel.height * 0.88:
            rules.scale_to_fit_height(second_panel.height * 0.88)
        rules.move_to(second_panel.get_center())
        rules.align_to(second_panel.get_left() + RIGHT * 0.18, LEFT)

        self.play(GrowArrow(vec_a), FadeIn(lab_a), run_time=1.0)
        self.next_slide()

        self.play(Write(rule_1), run_time=0.8)
        self.next_slide()

        self.play(GrowArrow(vec_b), FadeIn(lab_b), run_time=1.0)
        self.next_slide()

        self.play(Write(rule_2), run_time=0.9)
        self.next_slide()

        self.play(GrowArrow(vec_r), FadeIn(lab_r), run_time=1.0)
        self.next_slide()

        self.play(Write(rule_3), run_time=0.9)
        self.next_slide()

    def _build_direction_cases_slide(self, font_name):
        self._clear_foreground()

        title = Text(
            "Método Linha Poligonal",
            font=font_name,
            weight=BOLD,
            color=self.TITLE_COLOR,
            font_size=62,
        ).to_edge(UP, buff=0.45)

        panel_top = title.get_bottom()[1] - 0.95
        panel_bottom = -3.4
        panel_height = panel_top - panel_bottom
        total_width = config.frame_width - 1.3
        gap = 0.3
        usable_width = total_width - gap
        panel_w = usable_width / 2

        group_left = -total_width / 2
        first_center_x = group_left + panel_w / 2
        second_center_x = group_left + panel_w + gap + panel_w / 2
        center_y = (panel_top + panel_bottom) / 2

        first_panel = RoundedRectangle(
            corner_radius=0.22,
            width=panel_w,
            height=panel_height,
            fill_color=self.PANEL_FILL,
            fill_opacity=0.5,
            stroke_color=self.PANEL_STROKE,
            stroke_width=2.0,
        ).move_to([first_center_x, center_y, 0])

        second_panel = RoundedRectangle(
            corner_radius=0.22,
            width=panel_w,
            height=panel_height,
            fill_color=self.PANEL_FILL,
            fill_opacity=0.5,
            stroke_color=self.PANEL_STROKE,
            stroke_width=2.0,
        ).move_to([second_center_x, center_y, 0])

        topic_left = Text("Mesmo sentido", font=font_name, color=self.SUBTITLE_COLOR, font_size=34)
        topic_left.next_to(first_panel, UP, buff=0.16).align_to(first_panel, LEFT)

        topic_right = Text("Sentidos opostos", font=font_name, color=self.SUBTITLE_COLOR, font_size=34)
        topic_right.next_to(second_panel, UP, buff=0.16).align_to(second_panel, LEFT)
        topic_right.align_to(topic_left, UP)

        self.play(
            Write(title),
            FadeIn(first_panel),
            FadeIn(second_panel),
            FadeIn(topic_left, shift=0.1 * DOWN),
            FadeIn(topic_right, shift=0.1 * DOWN),
            run_time=1.2,
        )
        self.next_slide()

        # Left panel: same direction (horizontal)
        left_a_start = first_panel.get_left() + RIGHT * 1.0 + UP * 0.35
        left_a_end = left_a_start + RIGHT * 2.1
        left_b_end = left_a_end + RIGHT * 1.25
        left_r_start = left_a_start + DOWN * 0.65
        left_r_end = left_b_end + DOWN * 0.65

        left_vec_a = self._vector_arrow(left_a_start, left_a_end, color="#31D4FF", stroke_width=7)
        left_vec_b = self._vector_arrow(left_a_end, left_b_end, color="#FF4FD8", stroke_width=7)
        left_vec_r = self._vector_arrow(left_r_start, left_r_end, color="#FFE85E", stroke_width=8)

        left_lab_a = MathTex(r"|\vec{A}|=4", color="#31D4FF", font_size=36).next_to(left_vec_a, UP, buff=0.1)
        left_lab_b = MathTex(r"|\vec{B}|=2", color="#FF4FD8", font_size=36).next_to(left_vec_b, UP, buff=0.1)
        left_lab_r = MathTex(r"|\vec{R}|=6", color="#FFE85E", font_size=36).next_to(left_vec_r, DOWN, buff=0.08)
        left_formula = MathTex(r"R=A+B", color=self.CHALK_WHITE, font_size=40).move_to(first_panel.get_bottom() + UP * 0.42)

        # Right panel: A and B in side-by-side columns, R in B column.
        x_a = second_panel.get_left()[0] + second_panel.width * 0.29
        x_b = second_panel.get_left()[0] + second_panel.width * 0.62
        x_r = x_b + second_panel.width * 0.11

        right_a_start = np.array([x_a, second_panel.get_center()[1] - 0.75, 0.0])
        right_a_end = right_a_start + UP * 1.55

        # Start of B is horizontally aligned with end of A.
        right_b_start = np.array([x_b, right_a_end[1], 0.0])
        right_b_end = right_b_start + DOWN * 2.35

        # R measures the distance from start(A) to end(B), drawn on B column.
        right_r_start = np.array([x_r, right_a_start[1], 0.0])
        right_r_end = np.array([x_r, right_b_end[1], 0.0])

        right_vec_a = self._vector_arrow(right_a_start, right_a_end, color="#2EE6A6", stroke_width=7)
        right_vec_b = self._vector_arrow(right_b_start, right_b_end, color="#FF6A6A", stroke_width=7)
        right_vec_r = self._vector_arrow(right_r_start, right_r_end, color="#FFE85E", stroke_width=8)

        right_lab_a = MathTex(r"|\vec{A}|=3", color="#2EE6A6", font_size=32).next_to(right_vec_a, LEFT, buff=0.08)
        right_lab_b = MathTex(r"|\vec{B}|=5", color="#FF6A6A", font_size=32).next_to(right_vec_b, RIGHT, buff=0.08)
        right_lab_r = MathTex(r"|\vec{R}|=2", color="#FFE85E", font_size=32).next_to(right_vec_r, RIGHT, buff=0.08)

        head_tail_ref = DashedLine(
            right_a_end,
            right_b_start,
            color="#D7D7D7",
            stroke_width=2.2,
            dash_length=0.08,
        )
        top_ref = DashedLine(
            np.array([right_a_start[0], right_a_start[1], 0.0]),
            np.array([right_r_start[0], right_r_start[1], 0.0]),
            color="#D7D7D7",
            stroke_width=2.2,
            dash_length=0.08,
        )
        bottom_ref = DashedLine(
            np.array([right_b_end[0], right_b_end[1], 0.0]),
            np.array([right_r_end[0], right_r_end[1], 0.0]),
            color="#D7D7D7",
            stroke_width=2.2,
            dash_length=0.08,
        )
        right_formula = MathTex(r"R=A-B", color=self.CHALK_WHITE, font_size=40).move_to(second_panel.get_bottom() + UP * 0.42)

        self.play(GrowArrow(left_vec_a), FadeIn(left_lab_a), run_time=0.9)
        self.next_slide()

        self.play(GrowArrow(left_vec_b), FadeIn(left_lab_b), run_time=0.9)
        self.next_slide()

        self.play(GrowArrow(left_vec_r), FadeIn(left_lab_r), run_time=0.9)
        self.next_slide()

        self.play(GrowArrow(right_vec_a), FadeIn(right_lab_a), run_time=0.9)
        self.next_slide()

        self.play(GrowArrow(right_vec_b), FadeIn(right_lab_b), Create(head_tail_ref), run_time=0.9)
        self.next_slide()

        self.play(GrowArrow(right_vec_r), FadeIn(right_lab_r), Create(top_ref), Create(bottom_ref), run_time=0.9)
        self.next_slide()

        self.play(Write(left_formula), Write(right_formula), run_time=0.9)
        self.next_slide()

    def _build_perpendicular_slide(self, font_name):
        self._clear_foreground()

        title = Text(
            "Método Linha Poligonal",
            font=font_name,
            weight=BOLD,
            color=self.TITLE_COLOR,
            font_size=62,
        ).to_edge(UP, buff=0.45)

        topic = Text(
            "Direções perpendiculares",
            font=font_name,
            color=self.SUBTITLE_COLOR,
            font_size=38,
        ).next_to(title, DOWN, buff=0.18)

        panel_top = topic.get_bottom()[1] - 0.25
        panel_bottom = -3.45
        panel_height = panel_top - panel_bottom
        total_width = config.frame_width - 1.3
        gap = 0.25
        usable_width = total_width - gap
        first_w = usable_width * 0.6
        second_w = usable_width * 0.4

        group_left = -total_width / 2
        first_center_x = group_left + first_w / 2
        second_center_x = group_left + first_w + gap + second_w / 2
        center_y = (panel_top + panel_bottom) / 2

        first_panel = RoundedRectangle(
            corner_radius=0.22,
            width=first_w,
            height=panel_height,
            fill_color=self.PANEL_FILL,
            fill_opacity=0.5,
            stroke_color=self.PANEL_STROKE,
            stroke_width=2.0,
        ).move_to([first_center_x, center_y, 0])

        second_panel = RoundedRectangle(
            corner_radius=0.22,
            width=second_w,
            height=panel_height,
            fill_color=self.PANEL_FILL,
            fill_opacity=0.5,
            stroke_color=self.PANEL_STROKE,
            stroke_width=2.0,
        ).move_to([second_center_x, center_y, 0])

        topic.align_to(first_panel, LEFT)

        self.play(
            Write(title),
            FadeIn(topic, shift=0.1 * DOWN),
            FadeIn(first_panel),
            FadeIn(second_panel),
            run_time=1.2,
        )
        self.next_slide()

        # Left panel: perpendicular vectors (A horizontal, B vertical), centered in panel.
        unit_scale = 0.72
        p0 = np.array([-1.15, -0.95, 0.0])
        p1 = p0 + RIGHT * (3 * unit_scale)
        p2 = p1 + UP * (4 * unit_scale)

        vec_a = self._vector_arrow(p0, p1, color="#31D4FF", stroke_width=7)
        vec_b = self._vector_arrow(p1, p2, color="#FF4FD8", stroke_width=7)
        vec_r = self._vector_arrow(p0, p2, color="#FFE85E", stroke_width=8)

        lab_a = MathTex(r"\vec{A}=3", color="#31D4FF", font_size=40).next_to(vec_a, DOWN, buff=0.12)
        lab_b = MathTex(r"\vec{B}=4", color="#FF4FD8", font_size=40).next_to(vec_b, RIGHT, buff=0.12)
        lab_r = MathTex(r"\vec{R}=\vec{A}+\vec{B}", color="#FFE85E", font_size=40).next_to(vec_r, LEFT, buff=0.12)

        ra_size = 0.34
        right_angle = VGroup(
            Line(
                p1 + LEFT * ra_size,
                p1 + LEFT * ra_size + UP * ra_size,
                color=self.CHALK_WHITE,
                stroke_width=6,
            ),
            Line(
                p1 + LEFT * ra_size + UP * ra_size,
                p1 + UP * ra_size,
                color=self.CHALK_WHITE,
                stroke_width=6,
            ),
        )

        left_geometry = VGroup(vec_a, vec_b, vec_r, lab_a, lab_b, lab_r, right_angle)
        if left_geometry.width > first_panel.width * 0.84:
            left_geometry.scale_to_fit_width(first_panel.width * 0.84)
        if left_geometry.height > first_panel.height * 0.82:
            left_geometry.scale_to_fit_height(first_panel.height * 0.82)
        left_geometry.move_to(first_panel.get_center())

        self.play(GrowArrow(vec_a), FadeIn(lab_a), run_time=0.95)
        self.next_slide()

        self.play(GrowArrow(vec_b), FadeIn(lab_b), Create(right_angle), run_time=0.95)
        self.next_slide()

        self.play(GrowArrow(vec_r), FadeIn(lab_r), run_time=0.95)
        self.next_slide()

        # Right panel: high-school friendly, step-by-step calculation.
        calc_title = Text("Teorema de Pitágoras", font=font_name, color=self.SUBTITLE_COLOR, font_size=31)
        eq1 = MathTex(r"R^2=A^2+B^2", color=self.CHALK_WHITE, font_size=38)
        eq2 = MathTex(r"R^2=3^2+4^2", color=self.CHALK_WHITE, font_size=38)
        eq3 = MathTex(r"R^2=9+16", color=self.CHALK_WHITE, font_size=38)
        eq4 = MathTex(r"R^2=25", color=self.CHALK_WHITE, font_size=38)
        eq5 = MathTex(r"R=\sqrt{25}", color=self.CHALK_WHITE, font_size=38)
        eq6 = MathTex(r"R=5", color=self.RESULT_COLOR, font_size=44)

        calc_steps = VGroup(calc_title, eq1, eq2, eq3, eq4, eq5, eq6).arrange(DOWN, aligned_edge=LEFT, buff=0.21)
        if calc_steps.width > second_panel.width * 0.9:
            calc_steps.scale_to_fit_width(second_panel.width * 0.9)
        if calc_steps.height > second_panel.height * 0.9:
            calc_steps.scale_to_fit_height(second_panel.height * 0.9)
        calc_steps.move_to(second_panel.get_center())
        calc_steps.align_to(second_panel.get_left() + RIGHT * 0.18, LEFT)

        self.play(Write(calc_title), run_time=0.8)
        self.next_slide()

        self.play(Write(eq1), run_time=0.7)
        self.next_slide()

        self.play(Write(eq2), run_time=0.7)
        self.next_slide()

        self.play(Write(eq3), run_time=0.7)
        self.next_slide()

        self.play(Write(eq4), run_time=0.7)
        self.next_slide()

        self.play(Write(eq5), run_time=0.7)
        self.next_slide()

        self.play(Write(eq6), run_time=0.8)
        self.next_slide()

    def _build_parallelogram_slide(self, font_name):
        self._clear_foreground()

        title = Text(
            "Método Linha Poligonal",
            font=font_name,
            weight=BOLD,
            color=self.TITLE_COLOR,
            font_size=62,
        ).to_edge(UP, buff=0.45)

        topic = Text(
            "Caso geral - Regra do Paralelogramo",
            font=font_name,
            color=self.SUBTITLE_COLOR,
            font_size=36,
        ).next_to(title, DOWN, buff=0.18)

        panel_top = topic.get_bottom()[1] - 0.25
        panel_bottom = -3.45
        panel_height = panel_top - panel_bottom
        total_width = config.frame_width - 1.3
        gap = 0.25
        usable_width = total_width - gap
        first_w = usable_width * 0.6
        second_w = usable_width * 0.4

        group_left = -total_width / 2
        first_center_x = group_left + first_w / 2
        second_center_x = group_left + first_w + gap + second_w / 2
        center_y = (panel_top + panel_bottom) / 2

        first_panel = RoundedRectangle(
            corner_radius=0.22,
            width=first_w,
            height=panel_height,
            fill_color=self.PANEL_FILL,
            fill_opacity=0.5,
            stroke_color=self.PANEL_STROKE,
            stroke_width=2.0,
        ).move_to([first_center_x, center_y, 0])

        second_panel = RoundedRectangle(
            corner_radius=0.22,
            width=second_w,
            height=panel_height,
            fill_color=self.PANEL_FILL,
            fill_opacity=0.5,
            stroke_color=self.PANEL_STROKE,
            stroke_width=2.0,
        ).move_to([second_center_x, center_y, 0])

        topic.align_to(first_panel, LEFT)

        self.play(
            Write(title),
            FadeIn(topic, shift=0.1 * DOWN),
            FadeIn(first_panel),
            FadeIn(second_panel),
            run_time=1.2,
        )
        self.next_slide()

        # Left panel: general case with parallelogram rule.
        scale = 0.58
        p0 = np.array([-2.2, -1.05, 0.0])
        p1 = p0 + RIGHT * (5 * scale)
        b_dx = 4 * scale * 0.5
        b_dy = 4 * scale * np.sqrt(3) / 2
        p2 = p0 + np.array([b_dx, b_dy, 0.0])
        p3 = p1 + np.array([b_dx, b_dy, 0.0])

        vec_a = self._vector_arrow(p0, p1, color="#31D4FF", stroke_width=7)
        vec_b_origin = self._vector_arrow(p0, p2, color="#FF4FD8", stroke_width=7)
        vec_b_shift = self._vector_arrow(p1, p3, color="#FF4FD8", stroke_width=7)
        vec_b_trace = DashedVMobject(
            self._vector_arrow(p0, p2, color="#FF4FD8", stroke_width=7),
            num_dashes=26,
            dashed_ratio=0.58,
        ).set_stroke(color="#FF4FD8", width=5)
        vec_a_trace = DashedVMobject(
            self._vector_arrow(p2, p3, color="#31D4FF", stroke_width=7),
            num_dashes=26,
            dashed_ratio=0.58,
        ).set_stroke(color="#31D4FF", width=5)
        vec_r = self._vector_arrow(p0, p3, color="#FFE85E", stroke_width=8)

        base_a = Line(p0, p1)
        base_b = Line(p0, p2)
        theta_arc = Angle(base_a, base_b, radius=0.52, color=self.CHALK_WHITE, stroke_width=5)
        theta_label = MathTex(r"\theta=60^\circ", color=self.CHALK_WHITE, font_size=34).next_to(theta_arc, RIGHT, buff=0.08)

        lab_a = MathTex(r"A=5", color="#31D4FF", font_size=39).next_to(vec_a, DOWN, buff=0.12)
        lab_b = MathTex(r"B=4", color="#FF4FD8", font_size=39).next_to(vec_b_origin, LEFT, buff=0.04)
        lab_r = MathTex(r"\vec{R}=\vec{A}+\vec{B}", color="#FFE85E", font_size=38).next_to(vec_r, UP, buff=0.1)

        left_elements = VGroup(
            vec_a,
            vec_b_origin,
            vec_b_shift,
            vec_b_trace,
            vec_a_trace,
            vec_r,
            theta_arc,
            theta_label,
            lab_a,
            lab_b,
            lab_r,
        )
        if left_elements.width > first_panel.width * 0.88:
            left_elements.scale_to_fit_width(first_panel.width * 0.88)
        if left_elements.height > first_panel.height * 0.82:
            left_elements.scale_to_fit_height(first_panel.height * 0.82)
        left_elements.move_to(first_panel.get_center() + DOWN * 0.08)

        self.play(GrowArrow(vec_a), FadeIn(lab_a), run_time=1.0)
        self.next_slide()

        self.play(GrowArrow(vec_b_origin), FadeIn(lab_b), Create(theta_arc), FadeIn(theta_label), run_time=1.0)
        self.next_slide()

        self.play(
            TransformFromCopy(vec_b_origin, vec_b_shift),
            ReplacementTransform(vec_b_origin, vec_b_trace),
            lab_b.animate.next_to(vec_b_shift, RIGHT, buff=0.04),
            run_time=1.0,
        )
        self.next_slide()

        self.play(TransformFromCopy(vec_a, vec_a_trace), run_time=0.9)
        self.next_slide()

        self.play(GrowArrow(vec_r), FadeIn(lab_r), run_time=1.0)
        self.next_slide()

        # Right panel: full step-by-step calculation.
        calc_title = Text("Regra do paralelogramo", font=font_name, color=self.SUBTITLE_COLOR, font_size=31)
        eq1 = MathTex(r"R^2=A^2+B^2+2AB\cos(\theta)", color=self.CHALK_WHITE, font_size=34)
        eq2 = MathTex(r"R^2=5^2+4^2+2\cdot5\cdot4\cos(60^\circ)", color=self.CHALK_WHITE, font_size=34)
        eq3 = MathTex(r"R^2=25+16+40\cdot\frac{1}{2}", color=self.CHALK_WHITE, font_size=34)
        eq4 = MathTex(r"R^2=25+16+20", color=self.CHALK_WHITE, font_size=34)
        eq5 = MathTex(r"R^2=61", color=self.CHALK_WHITE, font_size=34)
        eq6 = MathTex(r"R=\sqrt{61}", color=self.CHALK_WHITE, font_size=34)
        eq7 = MathTex(r"R\approx7.81", color=self.RESULT_COLOR, font_size=40)

        calc_steps = VGroup(calc_title, eq1, eq2, eq3, eq4, eq5, eq6, eq7).arrange(DOWN, aligned_edge=LEFT, buff=0.17)
        if calc_steps.width > second_panel.width * 0.9:
            calc_steps.scale_to_fit_width(second_panel.width * 0.9)
        if calc_steps.height > second_panel.height * 0.9:
            calc_steps.scale_to_fit_height(second_panel.height * 0.9)
        calc_steps.move_to(second_panel.get_center())
        calc_steps.align_to(second_panel.get_left() + RIGHT * 0.18, LEFT)

        self.play(Write(calc_title), run_time=0.75)
        self.next_slide()
        self.play(Write(eq1), run_time=0.65)
        self.next_slide()
        self.play(Write(eq2), run_time=0.65)
        self.next_slide()
        self.play(Write(eq3), run_time=0.65)
        self.next_slide()
        self.play(Write(eq4), run_time=0.65)
        self.next_slide()
        self.play(Write(eq5), run_time=0.65)
        self.next_slide()
        self.play(Write(eq6), run_time=0.65)
        self.next_slide()
        self.play(Write(eq7), run_time=0.75)
        self.next_slide()

    def construct(self):
        self.board_bg = self._blackboard_background()
        self.add(self.board_bg)

        font_context = RegisterFont("Amita") if RegisterFont is not None else nullcontext(["Amita"])
        try:
            with font_context as fonts:
                active_font = fonts[0] if fonts else "Amita"
                self._build_intro_slide(active_font)
                self._build_polygon_method_slide(active_font)
                self._build_direction_cases_slide(active_font)
                self._build_perpendicular_slide(active_font)
                self._build_parallelogram_slide(active_font)
        except Exception:
            # Fallback prevents hard failure if font download is unavailable.
            self._build_intro_slide("Comic Neue")
            self._build_polygon_method_slide("Comic Neue")
            self._build_direction_cases_slide("Comic Neue")
            self._build_perpendicular_slide("Comic Neue")
            self._build_parallelogram_slide("Comic Neue")
