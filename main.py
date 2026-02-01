from manim import *
import numpy as np

# =============================================================================
# --- GENERAL STYLE VARIABLES ---
# =============================================================================
FONT_SIZE_TITLE = 72
FONT_SIZE_HEADING = 56
FONT_SIZE_SUBHEADING = 46
FONT_SIZE_SUBHEADING_REDUCED = 42
FONT_SIZE_TEXT = 34
FONT_SIZE_TEXT_S = 28
FONT_SIZE_SMALL = 20
PRIMARY_COLOR = YELLOW
HEADING_COLOR = WHITE 
SECONDARY_COLOR = BLUE_A
TEXT_COLOR = WHITE
BACKGROUND_COLOR = BLACK
BUFF_LARGE = 1.0
BUFF_MEDIUM = 0.5
BUFF_SMALL = 0.25

# =============================================================================
# --- OVER-ENGINEERED MANIMFOLIAGE CLASS ---
# =============================================================================
class ManimFoliage:
    def __init__(
        self,
        heading: str,
        bullet_points: list[str],
        heading_font_size: int = FONT_SIZE_HEADING,
        bullet_font_size: int = FONT_SIZE_TEXT,
        heading_color: str = HEADING_COLOR,
        bullet_color: str = TEXT_COLOR,
        heading_to_list_buff: float = BUFF_MEDIUM,
        item_buff: float = BUFF_SMALL,
        add_title_underline: bool = True,
        underline_color: str = PRIMARY_COLOR,
        underline_buff: float = BUFF_SMALL,
        use_bullets: bool = True,        # <-- new flag
        heading_kwargs: dict = None,
        bullet_kwargs: dict = None,
    ):
        self.heading_text = heading
        self.bullet_points_text = bullet_points
        self.use_bullets = use_bullets
        self.config = {
            "heading_font_size": heading_font_size,
            "bullet_font_size": bullet_font_size,
            "heading_color": heading_color,
            "bullet_color": bullet_color,
            "heading_to_list_buff": heading_to_list_buff,
            "item_buff": item_buff,
            "add_title_underline": add_title_underline,
            "underline_color": underline_color,
            "underline_buff": underline_buff,
            "heading_kwargs": heading_kwargs or {},
            "bullet_kwargs": bullet_kwargs or {},
        }

    def generate_mobjects(self) -> VGroup:
        heading_mobject = Text(
            self.heading_text,
            font_size=self.config["heading_font_size"],
            color=self.config["heading_color"],
            **self.config["heading_kwargs"]
        )

        underline_mobject = None
        if self.config["add_title_underline"]:
            underline_mobject = Line(
                start=heading_mobject.get_left(),
                end=heading_mobject.get_right(),
                color=self.config["underline_color"],
                stroke_width=2
            ).next_to(heading_mobject, DOWN, buff=self.config["underline_buff"])
        

        if self.use_bullets:

            bullet_list_mobject = BulletedList(
                *self.bullet_points_text,
                font_size=self.config["bullet_font_size"],
                color=self.config["bullet_color"],
                buff=self.config["item_buff"],
                **self.config["bullet_kwargs"]
            )
        else:
            bullet_list_mobject = VGroup(*[
                Text(text, font_size=self.config["bullet_font_size"], color=self.config["bullet_color"])
                for text in self.bullet_points_text
            ]).arrange(DOWN, aligned_edge=LEFT, buff=self.config["item_buff"])

        if underline_mobject:
            title_group = VGroup(heading_mobject, underline_mobject)
            final_group = VGroup(title_group, bullet_list_mobject)
            final_group.arrange(DOWN, buff=self.config["heading_to_list_buff"], aligned_edge=LEFT)
        else:
            final_group = VGroup(heading_mobject, bullet_list_mobject)
            final_group.arrange(DOWN, buff=self.config["heading_to_list_buff"], aligned_edge=LEFT)

        return final_group

# =============================================================================
# --- SCENE DEFINITIONS ---
# =============================================================================

class TitleSlide(Scene):
    def construct(self):
        title = Text("FRAKTALE", font_size=FONT_SIZE_TITLE, color=TEXT_COLOR).move_to(UP*2)
        subtitle = Text(
            "Wie kann ein Fraktal zwischen Linie und Fläche liegen?",
            font_size=FONT_SIZE_TEXT,
            color=TEXT_COLOR
        ).next_to(title, DOWN, buff=BUFF_MEDIUM)

        info_texts = ["Simon Müther", "Mathe-VTK", "28.01.2026"]
        info = VGroup(*[Text(t, font_size=FONT_SIZE_SMALL, color=TEXT_COLOR) for t in info_texts])\
            .arrange(DOWN, aligned_edge=LEFT)\
            .next_to(subtitle, DOWN, buff=BUFF_LARGE)\
            .shift(RIGHT*1.5 + DOWN*0.3)

        def make_tree(angle1, start_point=ORIGIN):
            group = VGroup()
            def tree(length, angle, point, angle1):
                line = Line(ORIGIN, length * UP, color=GREEN).shift(point).rotate(angle, about_point=point)
                group.add(line)
                if length > 0.05:
                    tree(length / 1.5, angle + angle1 * DEGREES, line.get_end(), angle1)
                    tree(length / 1.5, angle - angle1 * DEGREES, line.get_end(), angle1)
                return group
            return tree(1, 0, start_point, angle1)

        tree_group = make_tree(15, start_point=DOWN*1.5).shift(DOWN * 0.7 + LEFT * 1.5)
        self.play(AnimationGroup(
            *[Create(t) for t in tree_group],
            FadeIn(title),
            FadeIn(subtitle),
            lag_ratio=0.001
        ))

        for angle in range(15, 90, 4):
            self.play(Transform(
                tree_group,
                make_tree(angle, start_point=DOWN*1.5).shift(DOWN*0.7 + LEFT*1.5)
            ), run_time=0.04)

        self.play(FadeIn(info))



class KuestenQuiz(Scene):
    def construct(self):
        self.camera.background_color = BACKGROUND_COLOR

        # Bullet points für die Quizfrage
        bullet_points = [
            "a) 18.000 km",
            "b) 47.000 km",
            "c) 101.000 km",
            "d) kürzer als alle Werte",
            "e) länger als alle Werte"
        ]

        # Folie mit Frage und Optionen erstellen
        foliage = ManimFoliage(
            heading="Wie lange ist die Küste von Großbritannien?",
            bullet_points=bullet_points,
            heading_font_size=FONT_SIZE_SUBHEADING,
            bullet_font_size=FONT_SIZE_TEXT,
            heading_color=HEADING_COLOR,
            bullet_color=TEXT_COLOR,
            item_buff=BUFF_MEDIUM,
            heading_to_list_buff=BUFF_LARGE,
            add_title_underline=False,  # hier keine Unterstreichung nötig
            use_bullets=False
        )

        mobjects = foliage.generate_mobjects().move_to(ORIGIN)

        # Animation
        self.play(Write(mobjects))


class KuestenQuizLoesung(Scene):
    def construct(self):
        self.camera.background_color = BACKGROUND_COLOR

        bullet_points = [
            "a) 18.000 km",
            "b) 47.000 km",
            "c) 101.000 km",
            "d) kürzer als alle Werte",
            "e) länger als alle Werte"
        ]

        # Erstelle Folie mit Frage und Optionen
        foliage = ManimFoliage(
            heading="Wie lange ist die Küste von Großbritannien?",
            bullet_points=bullet_points,
            heading_font_size=FONT_SIZE_SUBHEADING,
            bullet_font_size=FONT_SIZE_TEXT,
            heading_color=HEADING_COLOR,
            bullet_color=TEXT_COLOR,
            item_buff=BUFF_MEDIUM,
            heading_to_list_buff=BUFF_LARGE,
            add_title_underline=False,
            use_bullets=False
        )

        mobjects = foliage.generate_mobjects().move_to(ORIGIN)
        self.add(mobjects)

        # Rahmen um die richtige Antwort
        rahmen = SurroundingRectangle(mobjects[1], color=GREEN, buff=BUFF_SMALL)
        self.play(Create(rahmen))
        # Farbe der Antwort ändern
        self.play(mobjects[1].animate.set_color(GREEN))
        # Erklärung schreiben
        erklaerung = Text("Aber Warum?", font_size=FONT_SIZE_SMALL, color=GREEN).next_to(rahmen, RIGHT)
        self.play(Write(erklaerung))

class LoesungSlide(Scene):
    def construct(self):
        self.camera.background_color = BACKGROUND_COLOR
        foliage_explainer = ManimFoliage(
            heading="Lösung",
            bullet_points=[
                "Sogenanntes Küstenlinien-Paradoxon",
                "Je genauer man schaut, desto länger wird die Küstenlinie",
                "Es kommt also auf die Größe des Messstabs an",
                "Küstenlinien sind sogenannte Fraktale"
            ],
            heading_font_size=FONT_SIZE_HEADING,
            bullet_font_size=FONT_SIZE_TEXT,
            heading_color=HEADING_COLOR,
            bullet_color=TEXT_COLOR,
            item_buff=BUFF_MEDIUM,
            add_title_underline=True,
            use_bullets=True
        )
        foliage_mobjects = foliage_explainer.generate_mobjects().move_to(ORIGIN)
        self.play(Write(foliage_mobjects))


class UnendlichesKuestenParadoxon(MovingCameraScene):
    def construct(self):
        title = Text("Das Küstenlinien-Paradoxon", font_size=FONT_SIZE_HEADING).to_edge(UP)
        self.add(title)

        # Adjusted fractal parameters
        def fractal_logic(t, layers=12):
            y, freq, amp = 0, [1, 3.1, 7.3, 19.7, 41.3, 89.7, 181.1, 401.3, 907.7, 2111.1, 4507.3, 9901.7], \
                            [0.8, 0.4, 0.2, 0.1, 0.05, 0.02, 0.01, 0.005, 0.002, 0.001, 0.0005, 0.0002]
            for n in range(layers):
                y += amp[n] * np.sin(freq[n] * t)
            return y

        def get_coast(t): return np.array([t, fractal_logic(t), 0])

        coastline = ParametricFunction(get_coast, t_range=[-5, 5], dt=0.0001, color=SECONDARY_COLOR)\
            .set_stroke(width=0.5)
        self.add(coastline)
        
        lineal_number = Integer(0, color=PRIMARY_COLOR, font_size=FONT_SIZE_SMALL*1.67)
        laenge_number = DecimalNumber(0, num_decimal_places=2, color=GREEN, font_size=FONT_SIZE_SMALL*1.67)

        stats = VGroup(
            Text("Lineal-Segmente:", font_size=FONT_SIZE_SMALL),
            lineal_number,
            Text("Länge:", font_size=FONT_SIZE_SMALL),
            laenge_number
        ).arrange(RIGHT, buff=BUFF_LARGE).to_edge(DOWN, buff=1.2)

        stats.add_background_rectangle(opacity=0.8, buff=BUFF_SMALL)
        self.add(stats)

        steps = [
            (3, 1.0, 0, "Mit wenigen, langen Einheiten."),
            (20, 1.0, 0, "Mit mehr, kürzeren Einheiten."),
            (150, 0.6, 1.7, "Noch feinere Messung."),
            (800, 0.3, 1.75, "Sehr feine Messung..."),  # zoom reduced
            (3000, 0.2, 1.755, "Extrem feine Messung..."),  # zoom reduced
        ]

        current_ruler = VMobject()
        initial_camera_frame_width = 14
        for i, (n_seg, cam_width_factor, x_target, explanation_text) in enumerate(steps):
            pts = [get_coast(t) for t in np.linspace(-5, 5, n_seg + 1)]
            new_ruler = VMobject().set_points_as_corners(pts)\
                .set_color(PRIMARY_COLOR)\
                .set_stroke(width=0.15 * (initial_camera_frame_width * cam_width_factor))

            dist = sum(np.linalg.norm(pts[j+1] - pts[j]) for j in range(len(pts)-1))

            if i > 1:
                self.play(
                    self.camera.frame.animate.set_width(initial_camera_frame_width * cam_width_factor)\
                        .move_to([x_target, fractal_logic(x_target), 0]),
                    run_time=2
                )
                self.wait(0.5)

            self.play(
                Transform(current_ruler, new_ruler),
                lineal_number.animate.set_value(n_seg),
                laenge_number.animate.set_value(dist),
                run_time=1.5
            )
            self.wait(1)

            

            self.play(self.camera.frame.animate.set_width(initial_camera_frame_width).move_to(ORIGIN), run_time=1.0)
            self.wait(0.5)
            explanation = Text(explanation_text, font_size=FONT_SIZE_SMALL).next_to(title, DOWN, buff=BUFF_MEDIUM)

            self.play(Write(explanation))
            self.wait(1.5)
            self.play(FadeOut(explanation))
            self.wait(4.5)
       



class Fraktale(Scene):
    def construct(self):
        self.camera.background_color = BACKGROUND_COLOR

        # Bullet points für die Folie
        bullet_points = [
            "Lateinisch: fractus = gebrochen",
            "Selbstähnlichkeit (bei mathematischen Fraktalen)",
            "Fraktale Dimension",
            "Unendliche Details"
        ]

        # Erstelle die Folie mit ManimFoliage
        foliage = ManimFoliage(
            heading="Fraktale",
            bullet_points=bullet_points,
            heading_font_size=FONT_SIZE_HEADING,
            bullet_font_size=FONT_SIZE_TEXT,
            heading_color=HEADING_COLOR,
            bullet_color=TEXT_COLOR,
            item_buff=BUFF_MEDIUM,
            add_title_underline=True
        )

        mobjects = foliage.generate_mobjects().move_to(ORIGIN)

        # Animationen
        self.play(Write(mobjects))

class Hausdorff_Dimension(Scene):
    def construct(self):
        self.camera.background_color = BACKGROUND_COLOR

        # Bullet points für die Folie
        bullet_points = [
            "Bietet Möglichkeit, Räumen eine Dimension zuzuordnen",
            "Zum Beispiel: Dreieck ist 2D, Würfel ist 3D",
            "Hausdorff-Dimension muss nicht ganzzahlig sein"
        ]

        # Erstelle die Folie mit ManimFoliage
        foliage = ManimFoliage(
            heading="Hausdorff-Dimension",
            bullet_points=bullet_points,
            heading_font_size=FONT_SIZE_HEADING,
            bullet_font_size=FONT_SIZE_TEXT,
            heading_color=HEADING_COLOR,
            bullet_color=TEXT_COLOR,
            item_buff=BUFF_MEDIUM,
            add_title_underline=True
        )

        mobjects = foliage.generate_mobjects().move_to(ORIGIN)

        # Animationen
        self.play(Write(mobjects))



class HausdorffDimensionIntro(ThreeDScene):
    def construct(self):
        self.camera.background_color = BLACK
        
        # --- Camera: plan view with slight tilt ---
        # phi ~20° tilts slightly so cube has depth, theta=0 looks along x-axis
        self.set_camera_orientation(phi=0*DEGREES, theta=-90*DEGREES, distance=20)

        # --- Scaling factor to fit everything ---
        scale_factor = 0.8

        # --- 1. Original shapes ---
        # Line (1D)
        line_orig = Line(LEFT, RIGHT, color=BLUE).scale(scale_factor).move_to(LEFT*5*scale_factor + UP*2*scale_factor)

        # Square (2D)
        square_orig = Square(side_length=2, color=YELLOW).scale(scale_factor).move_to(ORIGIN + UP*2*scale_factor)

        # Cube (3D)
        cube_orig = Cube(side_length=1.5*scale_factor, fill_opacity=1.0, color=GREEN).move_to(RIGHT*5*scale_factor + UP*2*scale_factor)
        cube_orig.rotate(10*DEGREES, axis=UP).rotate(10*DEGREES, axis=RIGHT)  # slight rotation for depth

        # Add original shapes
        self.add(line_orig, square_orig, cube_orig)
        self.wait(1)

        # --- 2. Split line ---
        line_parts = VGroup(
            Line(LEFT, ORIGIN, color=BLUE).scale(scale_factor),
            Line(ORIGIN, RIGHT, color=BLUE).scale(scale_factor)
        ).arrange(RIGHT, buff=0.5*scale_factor).move_to(line_orig.get_center() + DOWN*2*scale_factor)
        self.play(*[GrowFromCenter(part) for part in line_parts])
        self.wait(1)

        # --- 3. Split square ---
        square_split = VGroup(
            Square(side_length=1*scale_factor),
            Square(side_length=1*scale_factor),
            Square(side_length=1*scale_factor),
            Square(side_length=1*scale_factor)
        )
        square_split.arrange_in_grid(rows=2, cols=2, buff=0.3*scale_factor).move_to(square_orig.get_center() + DOWN*3*scale_factor)
        self.play(*[GrowFromCenter(sq) for sq in square_split])
        self.wait(1)
        

       


        # --- 4. Split cube (2x2x2) ---
        offset_size = 0.9*scale_factor  # increase spacing if you want

        offsets = [
            (-offset_size, -offset_size, -offset_size), (-offset_size, -offset_size, offset_size),
            (-offset_size, offset_size, -offset_size), (-offset_size, offset_size, offset_size),
            (offset_size, -offset_size, -offset_size), (offset_size, -offset_size, offset_size),
            (offset_size, offset_size, -offset_size), (offset_size, offset_size, offset_size)
        ]

        cube_parts = VGroup()
        for dx, dy, dz in offsets:
            c = Cube(side_length=0.7*scale_factor, fill_opacity=1.0, color=GREEN)
            # Position below original cube
            c.move_to(cube_orig.get_center() + np.array([dx, dy - 3*scale_factor, dz]))
            
            brightness_factor = 1 - 0.2*(-dz/offset_size)
            c.set_color(GREEN * brightness_factor)

            cube_parts.add(c)

        self.play(*[GrowFromCenter(c) for c in cube_parts])



class HausdorffLine(ThreeDScene):
    def construct(self):
        self.camera.background_color = BLACK
        self.set_camera_orientation(phi=0*DEGREES, theta=-90*DEGREES, distance=20)

        scale_factor = 0.8
        r = 1/2
        D = 1
        mass_scaling = r**D

        # Original line
        line_orig = Line(LEFT, RIGHT, color=BLUE).scale(scale_factor).move_to(ORIGIN + UP*1.5*scale_factor)
        self.add(line_orig)

        # Split line
        line_parts = VGroup(
            Line(LEFT, ORIGIN, color=BLUE).scale(scale_factor),
            Line(ORIGIN, RIGHT, color=BLUE).scale(scale_factor)
        ).arrange(RIGHT, buff=0.5*scale_factor).move_to(line_orig.get_center() + DOWN*2*scale_factor)
        self.play(*[GrowFromCenter(part) for part in line_parts])

        # Brace for r
        brace = Brace(line_parts[0], DOWN)  # brace below the line_parts
        r_label = MathTex(r"r = \frac{1}{2}").next_to(brace, DOWN, buff=0.1)
        self.play(GrowFromCenter(brace), Write(r_label))

        mass_label = MathTex(
            r"Masse = \frac{1}{2}",
            font_size=FONT_SIZE_TEXT
        ).next_to(brace, DOWN*4, buff=0.3)
        # Mass scaling label
        self.play(Write(mass_label))



class HausdorffSquare(ThreeDScene):
    def construct(self):
        self.camera.background_color = BLACK
        self.set_camera_orientation(phi=0*DEGREES, theta=-90*DEGREES, distance=20)

        scale_factor = 0.8
        r = 1/2
        D = 2
        mass_scaling = r**D

        # Original square
        square_orig = Square(side_length=2, color=YELLOW).scale(scale_factor).move_to(ORIGIN + UP*2*scale_factor+LEFT*3*scale_factor)
        self.add(square_orig)

        # Split squares (4 small squares)
        square_split = VGroup(
            Square(side_length=1*scale_factor),
            Square(side_length=1*scale_factor),
            Square(side_length=1*scale_factor),
            Square(side_length=1*scale_factor)
        )
        square_split.arrange_in_grid(rows=2, cols=2, buff=0.3*scale_factor).move_to(square_orig.get_center() + RIGHT*3*scale_factor)
        self.play(*[GrowFromCenter(sq) for sq in square_split])

        # Brace for r around **first square**
        brace = Brace(square_split[2], direction=DOWN, buff=0.1)
        r_label = MathTex(r"r = \frac{1}{2}").next_to(brace, DOWN, buff=0.1)
        self.play(GrowFromCenter(brace), Write(r_label))

        # Mass label
        mass_label = MathTex(
            r"Masse = \frac{1}{4} = \left(\frac{1}{2}\right)^2",
            font_size=FONT_SIZE_TEXT
        ).next_to(brace, DOWN*4, buff=0.3)
        self.play(Write(mass_label))



class HausdorffCube(ThreeDScene):
    def construct(self):
        self.camera.background_color = BLACK
        # Slightly tilted top-down view
        self.set_camera_orientation(phi=0*DEGREES, theta=-90*DEGREES, distance=20)

        scale_factor = 0.8
        r = 1/2
        D = 3
        mass_scaling = r**D

        # --- Original cube ---
        cube_orig = Cube(side_length=1.5*scale_factor, fill_opacity=1, color=GREEN)
        cube_orig.rotate(10*DEGREES, axis=UP).rotate(10*DEGREES, axis=RIGHT)
        cube_orig.move_to(ORIGIN + UP*2*scale_factor)
        self.add(cube_orig)

        # --- Split cubes (2x2x2) ---
        offset_size = 0.7*scale_factor
        offsets = [
            (-offset_size, -offset_size, -offset_size), (-offset_size, -offset_size, offset_size),
            (-offset_size, offset_size, -offset_size), (-offset_size, offset_size, offset_size),
            (offset_size, -offset_size, -offset_size), (offset_size, -offset_size, offset_size),
            (offset_size, offset_size, -offset_size), (offset_size, offset_size, offset_size)
        ]

        cube_parts = VGroup()
        for dx, dy, dz in offsets:
            c = Cube(side_length=0.7*scale_factor, fill_opacity=1, color=GREEN)
            # Position below original cube
            c.move_to(cube_orig.get_center() + np.array([dx + 4*scale_factor, dy , dz]))
            brightness_factor = 1 - 0.2*(-dz/offset_size)
            c.set_color(GREEN * brightness_factor)
            cube_parts.add(c)
        self.play(*[GrowFromCenter(c) for c in cube_parts])

        # --- Brace for r around **front-bottom-left cube** ---
        brace = Brace(cube_parts[1], direction=DOWN, buff=0.1)
        r_label = MathTex(r"r = \frac{1}{2}").next_to(brace, DOWN, buff=0.1)
        self.play(GrowFromCenter(brace), Write(r_label))

        # --- Mass label ---
        mass_label = MathTex(
            r"Masse = \frac{1}{8} = \left(\frac{1}{2}\right)^3",
            font_size=FONT_SIZE_TEXT
        ).next_to(brace, DOWN*4, buff=0.3)
        self.play(Write(mass_label))




class HausdorffFractal(ThreeDScene):
    def construct(self):
        self.camera.background_color = BLACK
        def sierpinski(order, p1, p2, p3):
            group = VGroup()
            stroke = max(0.5, 2 / (order + 1))
            if order == 0:
                triangle = Polygon(p1, p2, p3, color=BLUE, fill_opacity=0.5, stroke_width=stroke)
                group.add(triangle)
                return group
            # Mittelpunkte
            mid12 = (p1 + p2) / 2
            mid23 = (p2 + p3) / 2
            mid31 = (p3 + p1) / 2
            group.add(sierpinski(order-1, p1, mid12, mid31))
            group.add(sierpinski(order-1, mid12, p2, mid23))
            group.add(sierpinski(order-1, mid31, mid23, p3))
            return group

        # Eckpunkte des großen Dreiecks
        p1 = LEFT*3 + DOWN*2
        p2 = RIGHT*3 + DOWN*2
        p3 = UP*3

        triangle_group = sierpinski(0, p1, p2, p3)  # start mit Basis
        self.play(FadeIn(triangle_group))
        self.wait(0.3)

        max_order = 7
        for order in range(1, max_order + 1):
            new_group = sierpinski(order, p1, p2, p3)
            # Zähle N und r
            N = 3**order
            r = 0.5**order
            dim_value = np.log(N)/np.log(1/r)
            dim_tex = MathTex(f"D = \\frac{{\\log({N})}}{{\\log(1/{r:.2f})}} = {dim_value:.3f}", font_size=FONT_SIZE_TEXT)

            self.play(Transform(triangle_group, new_group),
                      run_time=1.5)
            self.wait(1/(max_order+1 - order))

        self.play(
            triangle_group.animate.scale(0.67).move_to(UP * 2 + RIGHT * 4),
            run_time=1
        )
        summary_text = Text(
            "Das Sierpinski-Dreieck ist ein selbstähnliches Dreieck, \ndas aus drei identischen Kopien seiner selbst aufgebaut ist.", font_size=FONT_SIZE_TEXT
        ).move_to(DOWN)
        self.play(Write(summary_text))
        self.wait(3)
        self.play(
            summary_text.animate.scale(0.4567).next_to(triangle_group, DOWN, buff=0.3),
            run_time=2
        )

        title_question = Paragraph(
            "Wie würden wir hier die \n Hausdorff-Dimension bestimmen?", 
            font_size=FONT_SIZE_SUBHEADING_REDUCED,
            alignment="left",
            color=HEADING_COLOR,
            line_spacing=1.2,
        )

        title_question.to_edge(LEFT, buff=0.5).to_edge(UP, buff=0.5)

        self.play(Write(title_question, run_time=3))


class HausdorffFractal2(ThreeDScene):
    def construct(self):
        self.camera.background_color = BLACK

        def sierpinski(order, p1, p2, p3):
            group = VGroup()

            stroke = max(0.5, 2 / (order + 1))
            if order == 0:
                triangle = Polygon(p1, p2, p3, color=BLUE, fill_opacity=0.5, stroke_width=stroke)
                group.add(triangle)
                return group

            mid12 = (p1 + p2) / 2
            mid23 = (p2 + p3) / 2
            mid31 = (p3 + p1) / 2

            group.add(sierpinski(order - 1, p1, mid12, mid31))
            group.add(sierpinski(order - 1, mid12, p2, mid23))
            group.add(sierpinski(order - 1, mid31, mid23, p3))
            return group

        # Eckpunkte
        p1 = LEFT * 3 + DOWN * 2
        p2 = RIGHT * 3 + DOWN * 2
        p3 = UP * 3

        # FINAL fractal (no animation buildup)
        max_order = 7
        triangle_group = sierpinski(max_order, p1, p2, p3)
        triangle_group.scale(0.67).move_to(UP * 2 + RIGHT * 4)

        self.add(triangle_group)

        # Summary text (final position)
        summary_text = Text(
            "Das Sierpinski-Dreieck ist ein selbstähnliches Dreieck,\n"
            "das aus drei identischen Kopien seiner selbst aufgebaut ist.",
            font_size=FONT_SIZE_TEXT,
        ).scale(0.4567)

        summary_text.next_to(triangle_group, DOWN, buff=0.3)
        self.add(summary_text)

        # Title question (fixed spacing + alignment)
        title_question = Paragraph(
            "Wie würden wir hier die\nHausdorff-Dimension bestimmen?",
            font_size=FONT_SIZE_SUBHEADING_REDUCED,
            alignment="left",
            color=HEADING_COLOR,
            line_spacing=1.25,
        )

        title_question.to_edge(LEFT, buff=0.5).to_edge(UP, buff=0.5)
        self.add(title_question)

        how_to = Text("Was haben wir vorher gemacht?", font_size=FONT_SIZE_TEXT, color=TEXT_COLOR)
        how_to.to_edge(LEFT, buff=0.5).shift(UP)
        self.play(Write(how_to))

        # --- Shape labels ---
        line_text = Text("Linie:", font_size=FONT_SIZE_TEXT, color=TEXT_COLOR)
        square_text = Text("Quadrat:", font_size=FONT_SIZE_TEXT, color=TEXT_COLOR)

        cube_text = Text("Würfel:", font_size=FONT_SIZE_TEXT, color=TEXT_COLOR)

        
        shapes_group = VGroup(line_text, square_text, cube_text).arrange(DOWN, aligned_edge=LEFT, buff=0.8)
        shapes_group.next_to(how_to, DOWN, buff=0.5)
        


        line_formula = MathTex(r"\frac{1}{2} = \left(\frac{1}{2}\right)^1", font_size=FONT_SIZE_TEXT, color=TEXT_COLOR)
        square_formula = MathTex(r"\frac{1}{4} = \left(\frac{1}{2}\right)^2", font_size=FONT_SIZE_TEXT, color=TEXT_COLOR)
        cube_formula = MathTex(r"\frac{1}{8} = \left(\frac{1}{2}\right)^3", font_size=FONT_SIZE_TEXT, color=TEXT_COLOR)

        formulas_group = VGroup(line_formula, square_formula, cube_formula).arrange(DOWN, aligned_edge=LEFT, buff=0.8)
        formulas_group.next_to(shapes_group, RIGHT, buff=0.5)

        for text, formula in zip(shapes_group, formulas_group):
            formula.align_to(text, UP)
            formula.shift(UP * 0.3)
        
        for shape, formula in zip(shapes_group, formulas_group):
            self.play(Write(shape), run_time=0.2)
            self.play(Write(formula), run_time=0.2)
            self.wait(0.1)
        
        self.wait(2)

        full_formula = MathTex(
            r"\text{Masse} = \text{Skala}^{\text{Dimension}}", font_size=FONT_SIZE_TEXT
        ).next_to(formulas_group, DOWN, aligned_edge=LEFT, buff=0.8)

        compact_formula = MathTex(r"m = s^d", font_size=FONT_SIZE_TEXT).move_to(full_formula.get_center())

        solve_formula = MathTex(r"d = \log_s(m)", font_size=FONT_SIZE_TEXT).move_to(full_formula.get_center())

        self.play(Write(full_formula))       # Show the German version
        self.wait(1)
        self.play(Transform(full_formula, compact_formula))  # Morph into m = s^d
        self.wait(1)
        self.play(Transform(full_formula, solve_formula))    # Solve for d
        self.wait(8)

        triangle_formula = solve_formula.copy()
        triangle_formula.next_to(triangle_group, DOWN, aligned_edge=RIGHT, buff=0.8).shift(LEFT).shift(DOWN * 0.5)
        self.play(TransformFromCopy(solve_formula, triangle_formula))
        self.wait(1)

        numeric_formula = MathTex(
            r"d = \log_3(2)", font_size=FONT_SIZE_TEXT
        ).move_to(triangle_formula.get_center())
        self.play(Transform(triangle_formula, numeric_formula))
        self.wait(1)

        approx_formula = MathTex(
            r"d \approx 1.585", font_size=FONT_SIZE_TEXT
        ).move_to(triangle_formula.get_center())
        self.play(Transform(triangle_formula, approx_formula))

class HausdorffCountingSmall(ThreeDScene):
    def construct(self):
        self.camera.background_color = BLACK

        # --- Load SVG coastline ---
        coastline = SVGMobject("gb-01.svg")
        coastline.set_color(BLUE)
        coastline.scale(1.5)  # scale to fit the screen
        coastline.move_to(ORIGIN)
        self.add(coastline)

        # --- Grid settings ---
        grid_size = 6      # covers -3 to 3 in x and y
        n_cells = 60
        cell_size = grid_size / n_cells

        # --- Create grid of rectangles ---
        grid_cells = VGroup()
        for i in range(n_cells):
            for j in range(n_cells):
                rect = Rectangle(
                    width=cell_size, height=cell_size,
                    stroke_color=YELLOW, stroke_opacity=0.2, stroke_width=1
                ).move_to(
                    np.array([i*cell_size - grid_size/2 + cell_size/2,
                              j*cell_size - grid_size/2 + cell_size/2, 0])
                )
                grid_cells.add(rect)
        self.add(grid_cells)

        # --- Highlight only the boxes that touch the coastline ---
        touching_cells = VGroup()
        for rect in grid_cells:
            rect_center = rect.get_center()
            for submobject in coastline:
                # Calculate the minimum distance from the rect center to any point on the submobject's path
                min_dist = np.min(np.linalg.norm(submobject.points - rect_center, axis=1))
                if min_dist < (cell_size / 2):
                    touching_cells.add(rect)
                    break # Move to the next rectangle once a match is found

        # --- Counter display ---
        counter = Integer(0).to_corner(UR).set_color(WHITE)
        self.add(counter)

        min_batch = 1
        max_batch = 10  # increase for more speed

        
        n = len(touching_cells)
        speed = 1.67
        i = 0

        while i < n:
            alpha = min(1.0, speed * i / n)

            batch_size = int(min_batch + (max_batch - min_batch) * alpha**2)
            batch_size = max(1, batch_size)

            remaining = n - i
            batch_size = min(batch_size, remaining)  # ← CRITICAL FIX

            batch = touching_cells[i : i + batch_size]

            self.play(
                *[cell.animate.set_fill(YELLOW, opacity=0.3) for cell in batch],
                counter.animate.set_value(i + batch_size),
                run_time=1 / config.frame_rate,
                rate_func=linear,
            )

            i += batch_size

        self.wait(1)




class HausdorffCounting(ThreeDScene):
    def construct(self):
        self.camera.background_color = BLACK

        # --- Load SVG coastline ---
        coastline = SVGMobject("gb-01.svg")
        coastline.set_color(BLUE)
        coastline.scale(3)  # scale to fit the screen
        coastline.move_to(ORIGIN)
        self.add(coastline)

        # --- Grid settings ---
        grid_size = 6      # covers -3 to 3 in x and y
        n_cells = 60
        cell_size = grid_size / n_cells

        # --- Create grid of rectangles ---
        grid_cells = VGroup()
        for i in range(n_cells):
            for j in range(n_cells):
                rect = Rectangle(
                    width=cell_size, height=cell_size,
                    stroke_color=YELLOW, stroke_opacity=0.2, stroke_width=1
                ).move_to(
                    np.array([i*cell_size - grid_size/2 + cell_size/2,
                              j*cell_size - grid_size/2 + cell_size/2, 0])
                )
                grid_cells.add(rect)
        self.add(grid_cells)

        # --- Highlight only the boxes that touch the coastline ---
        touching_cells = VGroup()
        for rect in grid_cells:
            rect_center = rect.get_center()
            for submobject in coastline:
                # Calculate the minimum distance from the rect center to any point on the submobject's path
                min_dist = np.min(np.linalg.norm(submobject.points - rect_center, axis=1))
                if min_dist < (cell_size / 2):
                    touching_cells.add(rect)
                    break # Move to the next rectangle once a match is found

        # --- Counter display ---
        counter = Integer(0).to_corner(UR).set_color(WHITE)
        self.add(counter)

        
        min_batch = 1
        max_batch = 10  # increase for more speed
        n = len(touching_cells)
        speed = 1.67
        i = 0

        while i < n:
            alpha = min(1.0, speed * i / n)

            batch_size = int(min_batch + (max_batch - min_batch) * alpha**2)
            batch_size = max(1, batch_size)

            remaining = n - i
            batch_size = min(batch_size, remaining)  # ← CRITICAL FIX

            batch = touching_cells[i : i + batch_size]

            self.play(
                *[cell.animate.set_fill(YELLOW, opacity=0.3) for cell in batch],
                counter.animate.set_value(i + batch_size),
                run_time=1 / config.frame_rate,
                rate_func=linear,
            )

            i += batch_size

        self.wait(1)






BUFF_MEDIUM = 0.5

# Example values
big_value = 375
small_value = 145
scale_factor = 2
m = 2.58


class HausdorffDimension(Scene):
    def construct(self):
        self.camera.background_color = BLACK

        # -----------------------------
        # Heading
        # -----------------------------
        foliage_explainer = ManimFoliage(
            heading="Berechnung der Hausdorff-Dimension",
            bullet_points=[
                "Schritt für Schritt Berechnung der Hausdorff-Dimension"
            ],
            heading_font_size=FONT_SIZE_HEADING - 3,
            bullet_font_size=FONT_SIZE_TEXT,
            heading_color=HEADING_COLOR,
            bullet_color=TEXT_COLOR,
            item_buff=BUFF_MEDIUM,
            add_title_underline=True,
            use_bullets=True
        )
        foliage_mobjects = foliage_explainer.generate_mobjects().move_to(UP*2)
        self.play(Write(foliage_mobjects))
        self.wait(4)

        # -----------------------------
        # General formula D = log_s(m)
        # -----------------------------
        general_formula = MathTex(r"D = \log_s(m)").next_to(foliage_mobjects, DOWN, buff=1)
        self.play(Write(general_formula))
        self.wait(3)

        # -----------------------------
        # Measured values list
        # -----------------------------
        big_value_text = Text(f"Größerer Wert: {big_value}", color=YELLOW, font_size=FONT_SIZE_TEXT).next_to(general_formula, DOWN, buff=0.5)
        small_value_text = Text(f"Kleinerer Wert: {small_value}", color=GREEN, font_size=FONT_SIZE_TEXT).next_to(big_value_text, DOWN, buff=0.3)
        scale_factor_text = Text(f"Scale Factor: {scale_factor}", color=BLUE, font_size=FONT_SIZE_TEXT).next_to(small_value_text, DOWN, buff=0.3)
        self.play(FadeIn(big_value_text), FadeIn(small_value_text), FadeIn(scale_factor_text))
        self.wait(0.3)

        # Rectangles around values
        big_rect = SurroundingRectangle(big_value_text, color=YELLOW, buff=0.1)
        small_rect = SurroundingRectangle(small_value_text, color=GREEN, buff=0.1)
        scale_rect = SurroundingRectangle(scale_factor_text, color=BLUE, buff=0.1)
        self.play(Create(big_rect), Create(small_rect), Create(scale_rect))
        self.wait(5)

        # Scrollable group
        all_content = VGroup(
            foliage_mobjects, general_formula,
            big_value_text, small_value_text, scale_factor_text,
            big_rect, small_rect, scale_rect
        )

        # -----------------------------
        # Step 1: Calculate mass m
        # -----------------------------
        # Make formula with empty placeholders first

        self.play(all_content.animate.shift(UP*1.5))
        mass_formula = MathTex(
            r"m = \frac{\text{Wert 1}}{\text{Wert 2}} = \frac{375}{145} = 2,58"
        ).next_to(scale_rect, DOWN, buff=0.7)
        self.play(Write(mass_formula))
        self.wait(4)

        
        # Scroll everything so formula is visible
        self.play(all_content.animate.shift(UP*1.5), mass_formula.animate.shift(UP*1.5))
        self.wait(0.5)

        # -----------------------------
        # Step 2: Calculate Hausdorff Dimension D
        # -----------------------------
        D = np.log(m)/np.log(scale_factor)
        dimension_formula = MathTex(r"D = \log_{" + f"{scale_factor}" + r"}(" + f"{m:.2f}" + r") = " + f"{D:.2f}").next_to(mass_formula, DOWN, buff=0.7)
        self.play(Write(dimension_formula))
        self.wait(1.5)

        # Scroll up slightly for interpretation
        self.play(all_content.animate.shift(UP*0.7), mass_formula.animate.shift(UP*0.7), dimension_formula.animate.shift(UP*0.7))
        self.wait(0.5)

        # -----------------------------
        # Step 3: Interpretation
        # -----------------------------
        interpretation = Text(
            "Fazit: Die Küste Großbritaniens ist 1,37 dimensional",
            font_size=FONT_SIZE_TEXT
        ).next_to(dimension_formula, DOWN, buff=0.7)
        self.play(FadeIn(interpretation))


class WoFraktale(Scene):
    def construct(self):
        self.camera.background_color = BACKGROUND_COLOR

        # Bullet points für die Folie
        bullet_points = [
            "Natur",
            "Mathematik",
            "Architektur"
        ]

        # Erstelle die Folie mit ManimFoliage
        foliage = ManimFoliage(
            heading="Wo gibt es Fraktale?",
            bullet_points=bullet_points,
            heading_font_size=FONT_SIZE_HEADING,
            bullet_font_size=FONT_SIZE_TEXT,
            heading_color=HEADING_COLOR,
            bullet_color=TEXT_COLOR,
            item_buff=BUFF_MEDIUM,
            add_title_underline=True
        )

        mobjects = foliage.generate_mobjects().move_to(ORIGIN)

        # Animationen
        self.play(Write(mobjects))

class NaturFraktale(Scene):
    def construct(self):
        self.camera.background_color = BACKGROUND_COLOR

        bullet_points = [
            "Pflanzen (Brokkoli, Wurzelsysteme von Bäumen)",
            "Landschaften (Küstenlinien, Wolken, Flussnetze)",
            "Biologie (Nervensysteme, Blutgefäße, Proteine)"
        ]

        foliage = ManimFoliage(
            heading="Fraktale in der Natur",
            bullet_points=bullet_points,
            heading_font_size=FONT_SIZE_HEADING,
            bullet_font_size=FONT_SIZE_TEXT,
            heading_color=HEADING_COLOR,
            bullet_color=TEXT_COLOR,
            item_buff=BUFF_MEDIUM,
            add_title_underline=True
        )

        mobjects = foliage.generate_mobjects().move_to(ORIGIN).shift(LEFT*1.1)
        self.play(Write(mobjects))

        image_files = [
            "broccoli.png",
            "wurzelsystem.png",
            "water.png",
            "nerves.png"
        ]
        MAX_WIDTH = 4

        current = ImageMobject(image_files[0]).scale(0.567)
        current.shift(RIGHT * 5).shift(DOWN)

        self.play(FadeIn(current))
        self.wait(3)

        for img_file in image_files[1:]:
            next_img = ImageMobject(img_file).scale(0.67)
            next_img.move_to(current).set_width(MAX_WIDTH)

            self.play(
                FadeOut(current),
                FadeIn(next_img),
            )
            self.wait(3)

            current = next_img





class MathematischeFraktale(Scene):
    def construct(self):
        self.camera.background_color = BACKGROUND_COLOR

        bullet_points = [
            "Mandelbrot-Menge",
            "Julia-Menge",
            "Koch-Kurve"
        ]

        foliage = ManimFoliage(
            heading="Fraktale in der Mathematik",
            bullet_points=bullet_points,
            heading_font_size=FONT_SIZE_HEADING,
            bullet_font_size=FONT_SIZE_TEXT,
            heading_color=HEADING_COLOR,
            bullet_color=TEXT_COLOR,
            item_buff=BUFF_MEDIUM,
            add_title_underline=True
        )

        mobjects = foliage.generate_mobjects().move_to(ORIGIN)
        self.play(Write(mobjects))

        
        image_files = [
            "mandelbrot.png",
            "julia.png",
            "koch.png",
        ]

        MAX_WIDTH = 4

        current = ImageMobject(image_files[0]).scale(1.8)
        current.shift(RIGHT * 5).shift(DOWN).shift(LEFT)

        self.play(FadeIn(current))
        self.wait(3)

        for img_file in image_files[1:]:
            next_img = ImageMobject(img_file).scale(1)
            next_img.move_to(current).set_width(MAX_WIDTH)

            self.play(
                FadeOut(current),
                FadeIn(next_img),
            )
            self.wait(3)

            current = next_img



class ArchitekturFraktale(Scene):
    def construct(self):
        self.camera.background_color = BACKGROUND_COLOR

        bullet_points = [
            "Straßennetze",
            "Kathedralen"
        ]

        foliage = ManimFoliage(
            heading="Fraktale in der Architektur",
            bullet_points=bullet_points,
            heading_font_size=FONT_SIZE_HEADING,
            bullet_font_size=FONT_SIZE_TEXT,
            heading_color=HEADING_COLOR,
            bullet_color=TEXT_COLOR,
            item_buff=BUFF_MEDIUM,
            add_title_underline=True
        )

        mobjects = foliage.generate_mobjects().move_to(ORIGIN)
        self.play(Write(mobjects))

        # --- Add images ---
        image_files = ["cathedral.png"]
        images = Group()
        for i, img_file in enumerate(image_files):
            img = ImageMobject(img_file).scale(1.5)
            img.shift(DOWN*1.2).shift(RIGHT*3) 
            images.add(img)
        self.play(FadeIn(images))
        self.wait(2)


class ImaginaryNumbersFractal(Scene):
    def construct(self):

        
        heading_foliage = ManimFoliage(
            heading="Warum brauchen Fraktale imaginäre Zahlen?",
            bullet_points=[],          # no bullets
            use_bullets=False,          # important
            heading_font_size=(FONT_SIZE_SUBHEADING),
            heading_color=HEADING_COLOR,
        )

        heading_mobject = heading_foliage.generate_mobjects()
        self.play(Write(heading_mobject))
        self.wait(4)
        self.play(Unwrite(heading_mobject))

        # Step 1 + 2: Complex plane (real + imaginary axis)
        axes = Axes(
            x_range=[-4, 4, 1],
            y_range=[-2, 4, 1],
            x_length=8,
            y_length=6,
            axis_config={
                "include_numbers": True,
                "font_size": 24,
            },
        )

        axes.shift(UP)

        axis_labels = axes.get_axis_labels(
            MathTex("\\text{Re}"),
            MathTex("\\text{Im}")
        )

        self.play(Create(axes), Write(axis_labels))
        self.wait(1)

        # Step 3: Show a point in the complex plane (z = 2 + 3i)
        z = -2 + 1j
        point = Dot(axes.coords_to_point(z.real, z.imag), color=YELLOW)
        coords = MathTex("z = -2 + i").next_to(point, DOWN)

        # Projection lines to axes
        x_line = axes.get_vertical_line(
            axes.coords_to_point(z.real, z.imag),
            color=YELLOW
        )
        y_line = axes.get_horizontal_line(
            axes.coords_to_point(z.real, z.imag),
            color=YELLOW
        )

        self.play(FadeIn(point), Write(coords))
        self.play(Create(x_line), Create(y_line))
        self.wait(2)

        # Step 4: Explanation text
        explanation = Tex(
            "Fraktale benötigen imaginäre Zahlen, \\\\"
            "um Werte im zweidimensionalen Raum \\\\"
            "darstellen zu können."
        ).scale(0.7).to_edge(DOWN)

        self.play(Write(explanation))
        self.wait(3)


class BMandelbrot(Scene):
    def construct(self):
        self.camera.background_color = BACKGROUND_COLOR

        # Bullet points für die Folie
        bullet_points = [
            "Mathematiker",
            "Untersuchte selbstähnliche Strukturen",
            "Gilt als Vater der fraktalen Geometrie",
            "Beschrieb Mandelbrot-Menge",
            "Zeigte: einfache Formeln können Komplexe Muster erzeugen",
        ]

        # Erstelle die Folie mit ManimFoliage
        foliage = ManimFoliage(
            heading="Benoît Mandelbrot",
            bullet_points=bullet_points,
            heading_font_size=FONT_SIZE_HEADING,
            bullet_font_size=FONT_SIZE_TEXT,
            heading_color=HEADING_COLOR,
            bullet_color=TEXT_COLOR,
            item_buff=BUFF_MEDIUM,
            add_title_underline=True
        )

        mobjects = foliage.generate_mobjects().move_to(ORIGIN)

        # Animationen
        self.play(Write(mobjects))


class MandelbrotMenge(Scene):
    def construct(self):
        self.camera.background_color = BACKGROUND_COLOR

        # Bullet points für die Folie
        bullet_points = [
            "Mathematisches Fraktal",
            "Benannt nach Benoît Mandelbrot",
            "Entsteht durch Iteration",
            "Unendliche Detailtiefe und Selbstähnlichkeit",
        ]

        # Erstelle die Folie mit ManimFoliage
        foliage = ManimFoliage(
            heading="Mandelbrot-Menge",
            bullet_points=bullet_points,
            heading_font_size=FONT_SIZE_HEADING,
            bullet_font_size=FONT_SIZE_TEXT,
            heading_color=HEADING_COLOR,
            bullet_color=TEXT_COLOR,
            item_buff=BUFF_MEDIUM,
            add_title_underline=True
        )

        text_group = foliage.generate_mobjects()
        text_group.to_edge(LEFT, buff=BUFF_LARGE)

        # Mandelbrot-Bild
        mandelbrot_image = ImageMobject("mandelbrot.jpg")
        mandelbrot_image.scale(1.2)
        mandelbrot_image.to_edge(RIGHT, buff=BUFF_LARGE)
        
        # Optional: leichter Rahmen fürs Bild (sieht sehr clean aus)
        image_frame = SurroundingRectangle(
            mandelbrot_image,
            color=PRIMARY_COLOR,
            buff=0.1,
            stroke_width=2
        )
        formula = MathTex(
            r"z_{n+1} = z_n^2 + c,\quad z_0 = 0",
            font_size=FONT_SIZE_SUBHEADING,
            color=TEXT_COLOR
        )

        formula.next_to(mandelbrot_image, DOWN, buff=BUFF_MEDIUM)
        # Animationen
        self.play(
            FadeIn(text_group, shift=RIGHT),
            FadeIn(mandelbrot_image, shift=LEFT),
            Create(image_frame),
            run_time=1.5
        )
        self.play(Write(formula))
        self.wait(4)


class EscapeKriteriumErklaerung(Scene):
    def construct(self):
        self.camera.background_color = BACKGROUND_COLOR

        # Title
        title = Text(
            "Escape-Kriterium der Mandelbrot-Menge",
            font_size=FONT_SIZE_SUBHEADING,
            color=HEADING_COLOR
        ).to_edge(UP)

        self.play(Write(title))
        self.wait(1)

        # Formula
        formula = MathTex(
            r"z_{n+1} = z_n^2 + c",
            r"\quad z_0 = 0",
            font_size=FONT_SIZE_SUBHEADING,
            color=PRIMARY_COLOR
        ).next_to(title, DOWN, buff=BUFF_MEDIUM)

        self.play(Write(formula))
        self.wait(1)

        # Explanation of variables
        expl_z = Tex(
            r"$z_n$ : aktueller Wert der Iteration",
            font_size=FONT_SIZE_TEXT,
            color=TEXT_COLOR
        )

        expl_c = Tex(
            r"$c$ : fester Punkt im komplexen Raum",
            font_size=FONT_SIZE_TEXT,
            color=TEXT_COLOR
        )

        expl_group = VGroup(expl_z, expl_c).arrange(DOWN, aligned_edge=LEFT)
        expl_group.next_to(formula, DOWN, buff=BUFF_MEDIUM)

        self.play(FadeIn(expl_group, shift=UP))
        self.wait(2)

        # Escape criterion explanation
        criterion = MathTex(
            r"\text{Falls } |z_n| > 2 \Rightarrow \text{Folge entkommt}",
            font_size=FONT_SIZE_TEXT,
            color=PRIMARY_COLOR
        ).next_to(expl_group, DOWN, buff=BUFF_MEDIUM)

        self.play(Write(criterion))
        self.wait(1.5)

        # Why radius 2
        why_text = Tex(
            "Warum 2?\n"
            "Ab diesem Radius wächst $z_n^2$ schneller\n"
            "als $c$ es ausgleichen kann.",
            font_size=FONT_SIZE_TEXT,
            color=TEXT_COLOR
        ).next_to(criterion, DOWN, buff=BUFF_MEDIUM)

        self.play(FadeIn(why_text))
        self.wait(3)

        # Final summary
        summary = Tex(
            "Punkte die nicht ausbrechen sind Teil der Mandelbrot-Menge",
            font_size=FONT_SIZE_TEXT,
            color=PRIMARY_COLOR
        ).to_edge(DOWN)

        self.play(Write(summary))
        self.wait(3)


class EscapeKriterium(Scene):
    def construct(self):
        self.camera.background_color = BACKGROUND_COLOR

        # Complex plane
        axes = Axes(
            x_range=[-3, 3, 1],
            y_range=[-3, 3, 1],
            x_length=6,
            y_length=6,
            axis_config={
                "include_numbers": True,
                "font_size": 24,
            },
        ).shift(UP * 1)

        labels = axes.get_axis_labels(
            MathTex("\\text{Re}"),
            MathTex("\\text{Im}")
        )

        self.play(Create(axes), Write(labels))

        # Escape circle |z| = 2
        escape_circle = Circle(
            radius=axes.x_axis.unit_size * 2,
            color=PRIMARY_COLOR
        ).move_to(axes.coords_to_point(0, 0))

        self.play(Create(escape_circle))
        self.wait(1)

        # Different c values
        c_values = [
            complex(0.3, 0.2),   # stays bounded
            complex(0.5, 0.6),   # escapes
            complex(-0.8, 0.9),  # borderline-ish
        ]

        colors = [BLUE, RED, GREEN]
        labels_text = ["bleibt", "entkommt", "entkommt"]

        legend_items = VGroup()
        for color, text, c in zip(colors, labels_text, c_values):
            dot = Dot(color=color)
            label = Tex(f"{text}: {c.real:.2f}+{c.imag:.2f}i", font_size=FONT_SIZE_SMALL).next_to(dot, RIGHT, buff=0.2)
            legend_items.add(VGroup(dot, label).arrange(RIGHT, buff=0.1))
        legend = legend_items.arrange(DOWN, aligned_edge=LEFT).to_corner(UR, buff=0.5)

        self.play(FadeIn(legend))
        self.wait(0.5)

        for c, color in zip(c_values, colors):
            z = 0j
            prev_point = axes.coords_to_point(0, 0)
            z_dot = Dot(prev_point, color=color)
            self.add(z_dot)

            for _ in range(6):
                z = z*z + c
                new_point = axes.coords_to_point(z.real, z.imag)

                line = Line(prev_point, new_point, color=color, stroke_width=2)

                self.play(
                    Create(line),
                    z_dot.animate.move_to(new_point),
                    run_time=0.5
                )

                prev_point = new_point

                # Stop drawing once it escapes
                if abs(z) > 2:
                    self.play(Indicate(escape_circle, color=color))
                    break

            self.wait(0.5)

        explanation = Tex(
            "Punkte die den Kreis verlassen sind entkommen und damit nicht Teil der Mandelbrot-Menge",
            font_size=FONT_SIZE_TEXT,
            color=TEXT_COLOR
        ).to_edge(DOWN)

        self.play(Write(explanation))
        self.wait(3)

class MandelbrotErklarung(Scene):
    def construct(self):
        self.camera.background_color = BACKGROUND_COLOR

        # Titel
        title = Text(
            "Die Mandelbrot-Menge",
            font_size=FONT_SIZE_HEADING,
            color=HEADING_COLOR
        ).to_edge(UP)
        self.play(Write(title))

        # Erklärungstext
        explanation = Tex(
            "Jeder Punkt $c$ im komplexen Raum wird getestet:\n"
            "Wenn die Folge $z_{n+1} = z_n^2 + c$ nicht entkommt,\n"
            "gehört $c$ zur Mandelbrot-Menge (schwarz).",
            font_size=FONT_SIZE_TEXT,
            color=TEXT_COLOR
        ).next_to(title, DOWN, buff=BUFF_MEDIUM)

        self.play(Write(explanation))
        self.wait(2)

        # Escape-time Erklärung
        escape_text = Tex(
            "Punkte, die entkommen, werden nach Iterationsanzahl eingefärbt:\n"
            "Schnelles Entkommen → helle Farbe, langsames Entkommen → dunkler",
            font_size=FONT_SIZE_TEXT,
            color=SECONDARY_COLOR
        ).next_to(explanation, DOWN, buff=BUFF_MEDIUM)

        self.play(Write(escape_text))
        self.wait(2)

        # Mandelbrot-Bild
        mandelbrot_image = ImageMobject("mandelbrot.jpg")
        mandelbrot_image.scale(1.25)
        mandelbrot_image.next_to(escape_text, DOWN*0.5, buff=BUFF_LARGE)

        self.play(FadeIn(mandelbrot_image, shift=UP*1.5))



class FraktalAnwendungen(Scene):
    def construct(self):
        self.camera.background_color = BACKGROUND_COLOR

        # Bullet points mit den wichtigsten Anwendungen
        
        bullet_points = [
            r"Natur \& Wissenschaft: B\"aume, K\"usten, Fl\"usse",
            r"Computergrafik: Landschaften, Wolken, Spezialeffekte",
            r"Technik: Antennendesign, Bildkompression",
            r"Mathematik \& Forschung: Chaos, Iteration, Dynamische Systeme",
        ]


        # Erstelle die Folie mit ManimFoliage
        foliage = ManimFoliage(
            heading="Anwendungen von Fraktalen",
            bullet_points=bullet_points,
            heading_font_size=FONT_SIZE_HEADING,
            bullet_font_size=FONT_SIZE_TEXT,
            heading_color=HEADING_COLOR,
            bullet_color=TEXT_COLOR,
            item_buff=BUFF_MEDIUM,
            add_title_underline=True
        )

        mobjects = foliage.generate_mobjects().move_to(ORIGIN)
        self.play(Write(mobjects))


class FraktalFazit(Scene):
    def construct(self):
        self.camera.background_color = BACKGROUND_COLOR

        # Bullet points für die Leitfrage + Fazit
        bullet_points = [
            "Fraktale haben eine nicht-ganzzahlige Dimension (Hausdorff-Dimension)",
            "Daher liegen sie zwischen Linie (1D) und Fläche (2D)",
            "Fraktale können deshalb unendlich viel Umfang, aber nur endliche Fläche haben",
        ]

        # Erstelle die Folie mit ManimFoliage
        foliage = ManimFoliage(
            heading="Fazit & Leitfrage",
            bullet_points=bullet_points,
            heading_font_size=FONT_SIZE_HEADING,
            bullet_font_size=FONT_SIZE_TEXT,
            heading_color=HEADING_COLOR,
            bullet_color=TEXT_COLOR,
            item_buff=BUFF_MEDIUM,
            heading_to_list_buff=BUFF_LARGE,
            add_title_underline=True,
            use_bullets=True
        )

        mobjects = foliage.generate_mobjects().move_to(ORIGIN)

        # Animation
        self.play(Write(mobjects))
        self.wait(5)

class Quellen(Scene):
    def construct(self):
        self.camera.background_color = BACKGROUND_COLOR

        bullet_points = [
            "https://de.wikipedia.org/wiki/Hausdorff-Dimension",
            "https://de.wikipedia.org/wiki/Fraktal",
            "https://www.weltderphysik.de/thema/chaos-und-ordnung/fraktale/",
            "https://www.zazow.com/mandelbrot/create.php",
            "https://www.youtube.com/watch?v=gB9n2gHsHN4",
            "https://staff.fim.uni-passau.de/~zumbraegel/fractals/fracmand.html",
            "https://www.youtube.com/watch?v=I_rw-AJqpCM",
            "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSBPldg_ZpMwLYAN0yQoNdUIN6rvy-hlNfgsg&s",
            "https://rspatial.org/raster/_images/frac1-1.png",
            "https://upload.wikimedia.org/wikipedia/commons/5/5d/Mandelbrot_set_with_coloured_environment.png",
        ]

        bullet_points = [
            url.replace("\\", r"\textbackslash{}")
               .replace("&", r"\&")
               .replace("%", r"\%")
               .replace("$", r"\$")
               .replace("#", r"\#")
               .replace("_", r"\_")
               .replace("{", r"\{")
               .replace("}", r"\}")
               .replace("~", r"\textasciitilde{}")
               .replace("^", r"\textasciicircum{}")
            for url in bullet_points
        ]

        foliage = ManimFoliage(
            heading="Quellen",
            bullet_points=bullet_points,
            heading_font_size=FONT_SIZE_HEADING,
            bullet_font_size=FONT_SIZE_SMALL,
            heading_color=HEADING_COLOR,
            bullet_color=TEXT_COLOR,
            item_buff=BUFF_SMALL,
            add_title_underline=True
        )

        mobjects = foliage.generate_mobjects().move_to(ORIGIN)
        self.play(Write(mobjects))



