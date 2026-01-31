from manim import *
from svgpathtools import svg2paths
import numpy as np

class KuestenQuiz(Scene):
    def construct(self):
        frage = Text("Wie lange ist die Küste von Großbritannien?", font_size=36)
        frage.to_edge(UP, buff=1)

        optionen = VGroup(
            Text("a) 18.000 km", font_size=30),
            Text("b) 47.000 km", font_size=30),
            Text("c) 101.000 km", font_size=30),
            Text("d) kürzer als alle Werte", font_size=30),
            Text("e) länger als alle Werte", font_size=30)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        optionen.next_to(frage, DOWN, buff=1)

        self.play(Write(frage))
        self.wait(1)
        self.play(Create(optionen), run_time=3)
        self.wait(2)


