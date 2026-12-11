from manim import *

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9
config.frame_height = 16


class LayerArchitecture(Scene):
    def construct(self):
        text = "#e8ecf5"
        background = "#070910"
        surface = "#0f111a"
        surface_raised = "#161925"
        primary = "#a8c4f0"
        secondary = "#c5b8e8"
        accent = "#b388eb"
        muted = "#95a1b5"
        success = "#88d4b0"

        self.camera.background_color = background

        title = Text(
            "How should a project be organized?",
            font_size=34,
            weight=BOLD,
            color=text,
        )
        title.scale_to_fit_width(7.7)
        title.to_edge(UP, buff=0.9)

        underline = Line(
            start=title.get_left() + DOWN * 0.38,
            end=title.get_right() + DOWN * 0.38,
            color=accent,
            stroke_width=5,
        )

        subtitle = Text(
            "Three clear layers. One predictable flow.",
            font_size=24,
            color=muted,
        )
        subtitle.next_to(underline, DOWN, buff=0.42)

        layers = [
            {
                "number": "01",
                "name": "Repository",
                "description": "Owns data access\nand persistence",
                "color": primary,
            },
            {
                "number": "02",
                "name": "Service",
                "description": "Coordinates business\nrules and workflows",
                "color": secondary,
            },
            {
                "number": "03",
                "name": "Server action",
                "description": "Handles the request\nand returns the result",
                "color": accent,
            },
        ]

        cards = []
        card_groups = []
        y_positions = (3.55, 0.15, -3.25)

        for layer, y_position in zip(layers, y_positions):
            card = RoundedRectangle(
                width=7.55,
                height=2.55,
                corner_radius=0.18,
                stroke_width=2,
                stroke_color=layer["color"],
                fill_color=surface_raised,
                fill_opacity=1,
            ).move_to(UP * y_position)

            accent_bar = Rectangle(
                width=0.12,
                height=1.85,
                stroke_width=0,
                fill_color=layer["color"],
                fill_opacity=1,
            ).move_to(card.get_left() + RIGHT * 0.32)

            number = Text(
                layer["number"],
                font_size=20,
                weight=BOLD,
                color=layer["color"],
            )
            number.move_to(card.get_left() + RIGHT * 0.88 + UP * 0.85)

            name = Text(
                layer["name"],
                font_size=30,
                weight=BOLD,
                color=text,
            )
            name.move_to(card.get_left() + RIGHT * 3.15 + UP * 0.48)
            name.scale_to_fit_width(4.25)

            description = Text(
                layer["description"],
                font_size=21,
                line_spacing=1.1,
                color=muted,
            )
            description.move_to(card.get_left() + RIGHT * 3.15 + DOWN * 0.42)
            description.scale_to_fit_width(4.6)

            group = VGroup(card, accent_bar, number, name, description)
            cards.append(card)
            card_groups.append(group)

        arrows = []
        for upper, lower in zip(card_groups, card_groups[1:]):
            arrow = Arrow(
                start=upper[0].get_bottom(),
                end=lower[0].get_top(),
                buff=0.24,
                stroke_width=5,
                tip_length=0.22,
                color=success,
            )
            arrows.append(arrow)

        self.play(FadeIn(title, shift=DOWN * 0.25), run_time=0.7)
        self.play(Create(underline), FadeIn(subtitle, shift=DOWN * 0.2), run_time=0.8)

        for group in card_groups:
            self.play(
                FadeIn(group, shift=RIGHT * 0.25),
                run_time=0.55,
            )

        for arrow in arrows:
            self.play(GrowArrow(arrow), run_time=0.55)

        flow_dot = Dot(
            radius=0.13,
            color=success,
        ).move_to(card_groups[0][0].get_center())
        flow_dot.set_z_index(2)
        self.play(FadeIn(flow_dot, scale=1.8), run_time=0.25)

        positions = [
            card_groups[0][0].get_center(),
            card_groups[1][0].get_center(),
            card_groups[2][0].get_center(),
            card_groups[1][0].get_center(),
            card_groups[0][0].get_center(),
        ]
        for position in positions[1:]:
            self.play(flow_dot.animate.move_to(position), run_time=0.62)

        self.play(FadeOut(flow_dot, scale=1.8), run_time=0.25)

        closing = VGroup(
            Line(
                start=LEFT * 1.15,
                end=RIGHT * 1.15,
                color=accent,
                stroke_width=4,
            ),
            Text(
                "Clear boundaries",
                font_size=28,
                weight=BOLD,
                color=text,
            ),
        ).arrange(DOWN, buff=0.28)
        closing.move_to(DOWN * 6.55)

        self.play(FadeIn(closing, shift=UP * 0.25), run_time=0.7)
        self.wait(1.5)
