from manim import *
from manim_slides import Slide


class VectorAdditionLesson(Slide):
    BG_COLOR = "#FCE7F0"
    CARD_FILL = "#FFFFFF"
    CARD_BORDER = "#E7C5D6"
    LEFT_PANEL_FILL = "#F8F1F5"
    RIGHT_PANEL_FILL = "#F5F8FC"

    INK = "#1E293B"
    MUTED = "#475569"
    A_COLOR = "#1D4ED8"
    B_COLOR = "#9F1239"
    R_COLOR = "#166534"
    ACCENT_PINK = "#9D174D"

    def clear_stage(self):
        if self.mobjects:
            self.play(*[FadeOut(mob) for mob in list(self.mobjects)], run_time=0.6)

    def fit_into_panel(self, mob, panel, width_ratio=0.9, height_ratio=0.9):
        max_w = panel.width * width_ratio
        max_h = panel.height * height_ratio
        if mob.width > max_w:
            mob.scale_to_fit_width(max_w)
        if mob.height > max_h:
            mob.scale_to_fit_height(max_h)
        mob.move_to(panel.get_center())
        return mob

    def build_split_layout(self, title, subtitle, left_ratio=0.34):
        card_w = config.frame_width * 0.8
        card_h = config.frame_height * 0.8
        card = RoundedRectangle(
            corner_radius=0.35,
            width=card_w,
            height=card_h,
            fill_color=self.CARD_FILL,
            fill_opacity=1,
            stroke_color=self.CARD_BORDER,
            stroke_width=2.2,
        )

        title_mob = Text(title, font_size=40, weight=BOLD, color=self.INK)
        title_mob.move_to(card.get_top() + DOWN * 0.55)

        subtitle_mob = Text(subtitle, font_size=24, color=self.MUTED)
        subtitle_mob.next_to(title_mob, DOWN, buff=0.1)

        divider_y = card.get_top()[1] - 1.55
        divider = Line(
            card.get_left() + RIGHT * 0.35 + UP * (divider_y - card.get_left()[1]),
            card.get_right() + LEFT * 0.35 + UP * (divider_y - card.get_right()[1]),
            color=self.CARD_BORDER,
            stroke_width=2,
        )

        body_top = divider_y - 0.25
        body_bottom = card.get_bottom()[1] + 0.33
        body_h = body_top - body_bottom

        inner_left = card.get_left()[0] + 0.35
        inner_right = card.get_right()[0] - 0.35
        inner_w = inner_right - inner_left
        gap = 0.35

        left_w = inner_w * left_ratio
        right_w = inner_w - left_w - gap

        center_y = (body_top + body_bottom) / 2

        left_panel = RoundedRectangle(
            corner_radius=0.2,
            width=left_w,
            height=body_h,
            fill_color=self.LEFT_PANEL_FILL,
            fill_opacity=1,
            stroke_color=self.CARD_BORDER,
            stroke_width=1.7,
        )
        left_panel.move_to([inner_left + left_w / 2, center_y, 0])

        right_panel = RoundedRectangle(
            corner_radius=0.2,
            width=right_w,
            height=body_h,
            fill_color=self.RIGHT_PANEL_FILL,
            fill_opacity=1,
            stroke_color=self.CARD_BORDER,
            stroke_width=1.7,
        )
        right_panel.move_to([left_panel.get_right()[0] + gap + right_w / 2, center_y, 0])

        return {
            "card": card,
            "title": title_mob,
            "subtitle": subtitle_mob,
            "divider": divider,
            "left": left_panel,
            "right": right_panel,
        }

    def build_single_layout(self, title, subtitle=""):
        card_w = config.frame_width * 0.8
        card_h = config.frame_height * 0.8
        card = RoundedRectangle(
            corner_radius=0.35,
            width=card_w,
            height=card_h,
            fill_color=self.CARD_FILL,
            fill_opacity=1,
            stroke_color=self.CARD_BORDER,
            stroke_width=2.2,
        )

        title_mob = Text(title, font_size=44, weight=BOLD, color=self.INK)
        title_mob.move_to(card.get_top() + DOWN * 0.58)

        subtitle_mob = None
        if subtitle:
            subtitle_mob = Text(subtitle, font_size=24, color=self.MUTED)
            subtitle_mob.next_to(title_mob, DOWN, buff=0.12)

        divider_y = card.get_top()[1] - 1.55
        divider = Line(
            card.get_left() + RIGHT * 0.35 + UP * (divider_y - card.get_left()[1]),
            card.get_right() + LEFT * 0.35 + UP * (divider_y - card.get_right()[1]),
            color=self.CARD_BORDER,
            stroke_width=2,
        )

        body_h = (divider_y - 0.22) - (card.get_bottom()[1] + 0.35)
        body_panel = RoundedRectangle(
            corner_radius=0.2,
            width=card.width - 0.7,
            height=body_h,
            fill_color=self.LEFT_PANEL_FILL,
            fill_opacity=1,
            stroke_color=self.CARD_BORDER,
            stroke_width=1.7,
        )
        body_panel.move_to([0, (divider_y + card.get_bottom()[1]) / 2 - 0.05, 0])

        return {
            "card": card,
            "title": title_mob,
            "subtitle": subtitle_mob,
            "divider": divider,
            "body": body_panel,
        }

    def show_split_layout(self, layout):
        self.play(
            FadeIn(layout["card"], shift=0.1 * UP),
            FadeIn(layout["left"]),
            FadeIn(layout["right"]),
            Write(layout["title"]),
            FadeIn(layout["subtitle"]),
            Create(layout["divider"]),
            run_time=1.1,
        )

    def show_single_layout(self, layout):
        anims = [
            FadeIn(layout["card"], shift=0.1 * UP),
            FadeIn(layout["body"]),
            Write(layout["title"]),
            Create(layout["divider"]),
        ]
        if layout["subtitle"] is not None:
            anims.append(FadeIn(layout["subtitle"]))
        self.play(*anims, run_time=1.1)

    def intro(self):
        layout = self.build_single_layout(
            "Vector Addition",
            "Polygonal method and decomposition method",
        )
        self.show_single_layout(layout)
        self.next_slide()

        lines = VGroup(
            Text("Class goal: understand how vectors combine.", font_size=33, color=self.INK),
            Text("We will use slow, step-by-step examples.", font_size=33, color=self.INK),
            Text("Every slide keeps formulas separate from diagrams.", font_size=33, color=self.INK),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.32)
        self.fit_into_panel(lines, layout["body"], width_ratio=0.9, height_ratio=0.75)

        for line in lines:
            self.play(FadeIn(line, shift=0.12 * UP), run_time=0.65)
            self.next_slide()

    def polygon_intro(self):
        self.clear_stage()
        layout = self.build_split_layout("1) Polygonal Method", "Head-to-tail rule")
        self.show_split_layout(layout)

        notes = VGroup(
            Text("Rule 1: draw vector A first.", font_size=26, color=self.INK),
            Text("Rule 2: place tail of B at head of A.", font_size=26, color=self.INK),
            Text("Rule 3: resultant R goes from first tail", font_size=26, color=self.INK),
            Text("to last head.", font_size=26, color=self.INK),
            MathTex(r"\vec{R}=\vec{A}+\vec{B}", color=self.R_COLOR, font_size=42),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        self.fit_into_panel(notes, layout["left"], width_ratio=0.9, height_ratio=0.88)

        plane = NumberPlane(
            x_range=[0, 6, 1],
            y_range=[0, 4, 1],
            x_length=5.9,
            y_length=3.6,
            background_line_style={"stroke_color": "#D7E1EE", "stroke_width": 1, "stroke_opacity": 0.9},
            axis_config={"color": "#334155", "stroke_width": 2},
        )
        plane.add_coordinates(font_size=20)
        self.fit_into_panel(plane, layout["right"], width_ratio=0.92, height_ratio=0.92)

        start = plane.c2p(0.8, 0.8)
        p1 = plane.c2p(3.2, 0.8)
        p2 = plane.c2p(5.0, 2.4)

        vec_a = Arrow(start, p1, buff=0, stroke_width=6, color=self.A_COLOR)
        vec_b = Arrow(p1, p2, buff=0, stroke_width=6, color=self.B_COLOR)
        vec_r = Arrow(start, p2, buff=0, stroke_width=7, color=self.R_COLOR)

        label_a = MathTex(r"\vec{A}", color=self.A_COLOR, font_size=34).next_to(vec_a, DOWN, buff=0.1)
        label_b = MathTex(r"\vec{B}", color=self.B_COLOR, font_size=34).next_to(vec_b, RIGHT, buff=0.12)
        label_r = MathTex(r"\vec{R}", color=self.R_COLOR, font_size=36).next_to(vec_r, UP, buff=0.1)

        self.play(FadeIn(notes), FadeIn(plane), run_time=0.9)
        self.next_slide()
        self.play(GrowArrow(vec_a), FadeIn(label_a), run_time=0.8)
        self.next_slide()
        self.play(GrowArrow(vec_b), FadeIn(label_b), run_time=0.8)
        self.next_slide()
        self.play(GrowArrow(vec_r), FadeIn(label_r), run_time=0.9)
        self.next_slide()

    def polygon_same_direction(self):
        self.clear_stage()
        layout = self.build_split_layout("1.a.1) Same Direction", "Example: 4 m east + 2 m east")
        self.show_split_layout(layout)

        steps = VGroup(
            Text("Both vectors point east.", font_size=27, color=self.INK),
            Text("Magnitudes add directly.", font_size=27, color=self.INK),
            MathTex(r"R = 4 + 2", font_size=42, color=self.INK),
            MathTex(r"R = 6\,\text{m east}", font_size=44, color=self.R_COLOR),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.24)
        self.fit_into_panel(steps, layout["left"], width_ratio=0.9, height_ratio=0.85)

        axes = Axes(
            x_range=[0, 7, 1],
            y_range=[-1, 1, 1],
            x_length=6.0,
            y_length=2.8,
            axis_config={"color": "#334155", "stroke_width": 2},
            tips=False,
        )
        self.fit_into_panel(axes, layout["right"], width_ratio=0.9, height_ratio=0.75)

        a = Arrow(axes.c2p(0.5, 0), axes.c2p(4.5, 0), buff=0, color=self.A_COLOR, stroke_width=7)
        b = Arrow(axes.c2p(4.5, 0), axes.c2p(6.5, 0), buff=0, color=self.B_COLOR, stroke_width=7)
        r = Arrow(axes.c2p(0.5, 0.55), axes.c2p(6.5, 0.55), buff=0, color=self.R_COLOR, stroke_width=8)

        la = Text("4 m", font_size=24, color=self.A_COLOR).next_to(a, DOWN, buff=0.12)
        lb = Text("2 m", font_size=24, color=self.B_COLOR).next_to(b, DOWN, buff=0.12)
        lr = Text("R", font_size=25, color=self.R_COLOR).next_to(r, UP, buff=0.1)

        self.play(FadeIn(steps[:2]), FadeIn(axes), run_time=0.9)
        self.next_slide()
        self.play(GrowArrow(a), FadeIn(la), run_time=0.7)
        self.next_slide()
        self.play(GrowArrow(b), FadeIn(lb), run_time=0.7)
        self.next_slide()
        self.play(GrowArrow(r), FadeIn(lr), FadeIn(steps[2:]), run_time=0.9)
        self.next_slide()

    def polygon_opposite_direction(self):
        self.clear_stage()
        layout = self.build_split_layout("1.a.2) Opposite Directions", "Example: 7 m east + 3 m west")
        self.show_split_layout(layout)

        steps = VGroup(
            Text("Directions are opposite.", font_size=27, color=self.INK),
            Text("So we subtract magnitudes.", font_size=27, color=self.INK),
            MathTex(r"R = 7 - 3", font_size=42, color=self.INK),
            MathTex(r"R = 4\,\text{m east}", font_size=44, color=self.R_COLOR),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.24)
        self.fit_into_panel(steps, layout["left"], width_ratio=0.9, height_ratio=0.85)

        axes = Axes(
            x_range=[0, 8, 1],
            y_range=[-1, 1, 1],
            x_length=6.1,
            y_length=2.8,
            axis_config={"color": "#334155", "stroke_width": 2},
            tips=False,
        )
        self.fit_into_panel(axes, layout["right"], width_ratio=0.9, height_ratio=0.75)

        a = Arrow(axes.c2p(0.5, 0), axes.c2p(7.5, 0), buff=0, color=self.A_COLOR, stroke_width=7)
        b = Arrow(axes.c2p(7.5, 0), axes.c2p(4.5, 0), buff=0, color=self.B_COLOR, stroke_width=7)
        r = Arrow(axes.c2p(0.5, 0.55), axes.c2p(4.5, 0.55), buff=0, color=self.R_COLOR, stroke_width=8)

        la = Text("7 m east", font_size=23, color=self.A_COLOR).next_to(a, DOWN, buff=0.12)
        lb = Text("3 m west", font_size=23, color=self.B_COLOR).next_to(b, UP, buff=0.1)

        self.play(FadeIn(steps[:2]), FadeIn(axes), run_time=0.9)
        self.next_slide()
        self.play(GrowArrow(a), FadeIn(la), run_time=0.75)
        self.next_slide()
        self.play(GrowArrow(b), FadeIn(lb), run_time=0.75)
        self.next_slide()
        self.play(GrowArrow(r), FadeIn(steps[2:]), run_time=0.9)
        self.next_slide()

    def polygon_perpendicular(self):
        self.clear_stage()
        layout = self.build_split_layout("1.a.3) Perpendicular", "Example: 3 m east + 4 m north")
        self.show_split_layout(layout)

        steps = VGroup(
            Text("Perpendicular vectors make a right triangle.", font_size=25, color=self.INK),
            MathTex(r"|R| = \sqrt{3^2 + 4^2}", font_size=40, color=self.INK),
            MathTex(r"|R| = 5\,\text{m}", font_size=44, color=self.R_COLOR),
            MathTex(r"\theta = \tan^{-1}(4/3) \approx 53^\circ", font_size=34, color=self.ACCENT_PINK),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        self.fit_into_panel(steps, layout["left"], width_ratio=0.92, height_ratio=0.88)

        plane = NumberPlane(
            x_range=[0, 5, 1],
            y_range=[0, 6, 1],
            x_length=5.8,
            y_length=3.8,
            background_line_style={"stroke_color": "#D7E1EE", "stroke_width": 1, "stroke_opacity": 0.9},
            axis_config={"color": "#334155", "stroke_width": 2},
        )
        plane.add_coordinates(font_size=18)
        self.fit_into_panel(plane, layout["right"], width_ratio=0.92, height_ratio=0.92)

        o = plane.c2p(0.7, 0.8)
        p1 = plane.c2p(3.7, 0.8)
        p2 = plane.c2p(3.7, 4.8)

        a = Arrow(o, p1, buff=0, color=self.A_COLOR, stroke_width=7)
        b = Arrow(p1, p2, buff=0, color=self.B_COLOR, stroke_width=7)
        r = Arrow(o, p2, buff=0, color=self.R_COLOR, stroke_width=8)

        d1 = DashedLine(o, p1, color="#64748B")
        d2 = DashedLine(p1, p2, color="#64748B")

        self.play(FadeIn(steps[:1]), FadeIn(plane), run_time=0.9)
        self.next_slide()
        self.play(GrowArrow(a), run_time=0.7)
        self.next_slide()
        self.play(GrowArrow(b), run_time=0.7)
        self.next_slide()
        self.play(Create(d1), Create(d2), GrowArrow(r), FadeIn(steps[1:]), run_time=1.0)
        self.next_slide()

    def polygon_any_angle(self):
        self.clear_stage()
        layout = self.build_split_layout(
            "1.a.4) Any Angle (Cosine Law)",
            "Example: A=8 m, B=5 m, angle=60 deg",
            left_ratio=0.37,
        )
        self.show_split_layout(layout)

        steps = VGroup(
            Text("Use tail-to-tail first to read the angle.", font_size=24, color=self.INK),
            Text("Then slide B parallel to use head-to-tail.", font_size=24, color=self.INK),
            MathTex(r"|R|=\sqrt{8^2 + 5^2 + 2\cdot8\cdot5\cos 60^\circ}", font_size=33, color=self.INK),
            MathTex(r"|R|=\sqrt{129}\approx 11.4\,\text{m}", font_size=38, color=self.R_COLOR),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        self.fit_into_panel(steps, layout["left"], width_ratio=0.94, height_ratio=0.9)

        plane = NumberPlane(
            x_range=[0, 12, 1],
            y_range=[0, 7, 1],
            x_length=6.4,
            y_length=3.9,
            background_line_style={"stroke_color": "#D7E1EE", "stroke_width": 1, "stroke_opacity": 0.9},
            axis_config={"color": "#334155", "stroke_width": 2},
        )
        self.fit_into_panel(plane, layout["right"], width_ratio=0.92, height_ratio=0.92)

        o = plane.c2p(1.0, 1.0)
        a_head = plane.c2p(8.6, 1.0)
        b_same = plane.c2p(3.5, 4.5)
        b_shift = plane.c2p(11.1, 4.5)

        vec_a = Arrow(o, a_head, buff=0, color=self.A_COLOR, stroke_width=7)
        vec_b_same = Arrow(o, b_same, buff=0, color=self.B_COLOR, stroke_width=7)
        vec_b_shift = Arrow(a_head, b_shift, buff=0, color=self.B_COLOR, stroke_width=7)
        vec_r = Arrow(o, b_shift, buff=0, color=self.R_COLOR, stroke_width=8)

        angle = Angle(Line(o, a_head), Line(o, b_same), radius=0.6, color=self.ACCENT_PINK)
        angle_label = MathTex(r"60^\circ", font_size=30, color=self.ACCENT_PINK).next_to(angle, RIGHT, buff=0.1)

        self.play(FadeIn(steps[:1]), FadeIn(plane), run_time=0.9)
        self.next_slide()
        self.play(GrowArrow(vec_a), GrowArrow(vec_b_same), Create(angle), FadeIn(angle_label), run_time=1.0)
        self.next_slide()
        self.play(FadeIn(steps[1]), TransformFromCopy(vec_b_same, vec_b_shift), run_time=0.9)
        self.next_slide()
        self.play(GrowArrow(vec_r), FadeIn(steps[2:]), run_time=1.0)
        self.next_slide()

    def decomposition_intro(self):
        self.clear_stage()
        layout = self.build_split_layout("1.b) Decomposition Method", "Break vectors into x and y components")
        self.show_split_layout(layout)

        steps = VGroup(
            Text("Step 1: find each x-component.", font_size=26, color=self.INK),
            Text("Step 2: find each y-component.", font_size=26, color=self.INK),
            Text("Step 3: add all x values and all y values.", font_size=26, color=self.INK),
            Text("Step 4: rebuild resultant from Rx and Ry.", font_size=26, color=self.INK),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.24)
        self.fit_into_panel(steps, layout["left"], width_ratio=0.92, height_ratio=0.86)

        plane = NumberPlane(
            x_range=[0, 6, 1],
            y_range=[0, 5, 1],
            x_length=5.8,
            y_length=3.7,
            background_line_style={"stroke_color": "#D7E1EE", "stroke_width": 1, "stroke_opacity": 0.9},
            axis_config={"color": "#334155", "stroke_width": 2},
        )
        self.fit_into_panel(plane, layout["right"], width_ratio=0.92, height_ratio=0.92)

        o = plane.c2p(0.8, 0.8)
        p = plane.c2p(4.2, 3.2)
        px = plane.c2p(4.2, 0.8)

        vec = Arrow(o, p, buff=0, color=self.A_COLOR, stroke_width=8)
        cx = DashedLine(o, px, color="#64748B")
        cy = DashedLine(px, p, color="#64748B")

        lx = MathTex(r"V_x", color=self.ACCENT_PINK, font_size=34).next_to(cx, DOWN, buff=0.1)
        ly = MathTex(r"V_y", color=self.ACCENT_PINK, font_size=34).next_to(cy, RIGHT, buff=0.1)

        self.play(FadeIn(steps[:2]), FadeIn(plane), run_time=0.9)
        self.next_slide()
        self.play(GrowArrow(vec), run_time=0.7)
        self.next_slide()
        self.play(Create(cx), Create(cy), FadeIn(lx), FadeIn(ly), FadeIn(steps[2:]), run_time=1.0)
        self.next_slide()

    def decomposition_example_grid(self):
        self.clear_stage()
        layout = self.build_split_layout(
            "1.b.1) Example 1 (Grid, no sin/cos)",
            "A=(5,2), B=(-2,4)",
            left_ratio=0.38,
        )
        self.show_split_layout(layout)

        notes = VGroup(
            MathTex(r"A_x=+5,\ A_y=+2", font_size=33, color=self.A_COLOR),
            MathTex(r"B_x=-2,\ B_y=+4", font_size=33, color=self.B_COLOR),
            MathTex(r"R_x=5+(-2)=3", font_size=34, color=self.INK),
            MathTex(r"R_y=2+4=6", font_size=34, color=self.INK),
            MathTex(r"\vec{R}=(3,6)", font_size=38, color=self.R_COLOR),
            MathTex(r"|R|=\sqrt{3^2+6^2}=\sqrt{45}\approx 6.7", font_size=33, color=self.R_COLOR),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        self.fit_into_panel(notes, layout["left"], width_ratio=0.95, height_ratio=0.9)

        plane = NumberPlane(
            x_range=[-3, 7, 1],
            y_range=[0, 8, 1],
            x_length=6.2,
            y_length=4.0,
            background_line_style={"stroke_color": "#CBD6E5", "stroke_width": 1.2, "stroke_opacity": 1},
            axis_config={"color": "#334155", "stroke_width": 2},
        )
        plane.add_coordinates(font_size=16)
        self.fit_into_panel(plane, layout["right"], width_ratio=0.92, height_ratio=0.92)

        o = plane.c2p(0, 0)
        a_end = plane.c2p(5, 2)
        b_end = plane.c2p(-2, 4)
        r_end = plane.c2p(3, 6)

        vec_a = Arrow(o, a_end, buff=0, color=self.A_COLOR, stroke_width=7)
        vec_b = Arrow(o, b_end, buff=0, color=self.B_COLOR, stroke_width=7)
        vec_r = Arrow(o, r_end, buff=0, color=self.R_COLOR, stroke_width=8)

        ax_line = DashedLine(o, plane.c2p(5, 0), color="#64748B")
        ay_line = DashedLine(plane.c2p(5, 0), a_end, color="#64748B")
        bx_line = DashedLine(o, plane.c2p(-2, 0), color="#64748B")
        by_line = DashedLine(plane.c2p(-2, 0), b_end, color="#64748B")

        self.play(FadeIn(notes[:2]), FadeIn(plane), run_time=0.9)
        self.next_slide()
        self.play(GrowArrow(vec_a), GrowArrow(vec_b), run_time=0.9)
        self.next_slide()
        self.play(Create(ax_line), Create(ay_line), Create(bx_line), Create(by_line), run_time=0.9)
        self.next_slide()
        self.play(FadeIn(notes[2:]), GrowArrow(vec_r), run_time=1.0)
        self.next_slide()

    def decomposition_example_trig(self):
        self.clear_stage()
        layout = self.build_split_layout(
            "1.b.2) Example 2 (No grid, use sin/cos)",
            "A=10 N at 30 deg above east, B=8 N east",
            left_ratio=0.41,
        )
        self.show_split_layout(layout)

        notes = VGroup(
            MathTex(r"A_x = 10\cos 30^\circ = 8.66", font_size=30, color=self.A_COLOR),
            MathTex(r"A_y = 10\sin 30^\circ = 5", font_size=30, color=self.A_COLOR),
            MathTex(r"B_x=8,\ B_y=0", font_size=30, color=self.B_COLOR),
            MathTex(r"R_x=8.66+8=16.66", font_size=31, color=self.INK),
            MathTex(r"R_y=5+0=5", font_size=31, color=self.INK),
            MathTex(r"|R|=\sqrt{16.66^2+5^2}\approx 17.39\,N", font_size=31, color=self.R_COLOR),
            MathTex(r"\theta=\tan^{-1}(5/16.66)\approx 16.7^\circ", font_size=31, color=self.ACCENT_PINK),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        self.fit_into_panel(notes, layout["left"], width_ratio=0.96, height_ratio=0.92)

        axes = Axes(
            x_range=[0, 19, 2],
            y_range=[0, 9, 1],
            x_length=6.1,
            y_length=3.9,
            axis_config={"color": "#334155", "stroke_width": 2, "include_ticks": True},
            tips=True,
        )
        axes.add_coordinates(font_size=16)
        self.fit_into_panel(axes, layout["right"], width_ratio=0.92, height_ratio=0.92)

        o = axes.c2p(0, 0)
        a_end = axes.c2p(8.66, 5)
        b_end = axes.c2p(8, 0)
        r_end = axes.c2p(16.66, 5)

        vec_a = Arrow(o, a_end, buff=0, color=self.A_COLOR, stroke_width=7)
        vec_b = Arrow(o, b_end, buff=0, color=self.B_COLOR, stroke_width=7)
        vec_r = Arrow(o, r_end, buff=0, color=self.R_COLOR, stroke_width=8)

        a_x = DashedLine(o, axes.c2p(8.66, 0), color="#64748B")
        a_y = DashedLine(axes.c2p(8.66, 0), a_end, color="#64748B")

        angle = Angle(Line(o, axes.c2p(4, 0)), Line(o, a_end), radius=0.45, color=self.ACCENT_PINK)
        angle_label = MathTex(r"30^\circ", font_size=30, color=self.ACCENT_PINK).next_to(angle, RIGHT, buff=0.1)

        self.play(FadeIn(notes[:3]), FadeIn(axes), run_time=0.9)
        self.next_slide()
        self.play(GrowArrow(vec_a), GrowArrow(vec_b), Create(angle), FadeIn(angle_label), run_time=1.0)
        self.next_slide()
        self.play(Create(a_x), Create(a_y), FadeIn(notes[3:5]), run_time=0.9)
        self.next_slide()
        self.play(GrowArrow(vec_r), FadeIn(notes[5:]), run_time=1.0)
        self.next_slide()

    def closing(self):
        self.clear_stage()
        layout = self.build_single_layout("Lesson Summary")
        self.show_single_layout(layout)

        recap = VGroup(
            Text("Polygonal method: head-to-tail drawing.", font_size=31, color=self.INK),
            Text("Same direction add, opposite direction subtract.", font_size=31, color=self.INK),
            Text("Perpendicular vectors use the Pythagorean relation.", font_size=31, color=self.INK),
            Text("Any angle can use cosine law.", font_size=31, color=self.INK),
            Text("Decomposition: add all x and add all y.", font_size=31, color=self.INK),
            Text("Always sketch first, then calculate.", font_size=33, color=self.ACCENT_PINK),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.24)
        self.fit_into_panel(recap, layout["body"], width_ratio=0.92, height_ratio=0.88)

        for line in recap:
            self.play(FadeIn(line, shift=0.1 * UP), run_time=0.6)
            self.next_slide()

    def construct(self):
        self.camera.background_color = ManimColor(self.BG_COLOR)

        self.intro()
        self.polygon_intro()
        self.polygon_same_direction()
        self.polygon_opposite_direction()
        self.polygon_perpendicular()
        self.polygon_any_angle()
        self.decomposition_intro()
        self.decomposition_example_grid()
        self.decomposition_example_trig()
        self.closing()
