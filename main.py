
from kivy.app import App
from kivy.uix.widget import Widget
from kivy.clock import Clock
from kivy.graphics import Color, Ellipse, Line
from kivy.core.window import Window
import math

class LizardGame(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.target = [400, 300]
        self.lizard = [300, 200]
        self.angle = 0
        Clock.schedule_interval(self.update, 1/60)

    def on_touch_down(self, touch):
        self.target = list(touch.pos)
        return True

    def on_touch_move(self, touch):
        self.target = list(touch.pos)
        return True

    def update(self, dt):
        dx = self.target[0] - self.lizard[0]
        dy = self.target[1] - self.lizard[1]

        self.angle = math.atan2(dy, dx)

        self.lizard[0] += dx * min(5 * dt, 1)
        self.lizard[1] += dy * min(5 * dt, 1)

        self.draw_game()

    def draw_game(self):
        x, y = self.lizard
        a = self.angle

        def point(distance, side=0):
            return (
                x + math.cos(a) * distance - math.sin(a) * side,
                y + math.sin(a) * distance + math.cos(a) * side
            )

        with self.canvas:
            self.canvas.clear()

            # Background
            Color(0.04, 0.12, 0.08)
            Ellipse(pos=(0, 0), size=(self.width*3, self.height*3))

            # Tail
            Color(0.15, 0.75, 0.25)
            tail = [point(-15), point(-35), point(-55)]
            Line(points=[v for p in tail for v in p], width=5)

            # Legs
            for distance in [-15, 10]:
                for side in [-1, 1]:
                    p1 = point(distance, side*9)
                    p2 = point(distance-9, side*20)
                    Line(points=[*p1, *p2], width=4)

            # Body
            Color(0.15, 0.85, 0.25)
            Ellipse(pos=(x-22, y-13), size=(44, 26))

            # Head
            hx, hy = point(23)
            Color(0.2, 0.95, 0.3)
            Ellipse(pos=(hx-12, hy-12), size=(24, 24))

            # Eyes
            for side in [-1, 1]:
                ex, ey = point(29, side*6)
                Color(1, 1, 1)
                Ellipse(pos=(ex-4, ey-4), size=(8, 8))
                Color(0, 0, 0)
                Ellipse(pos=(ex-2, ey-2), size=(4, 4))

            # Touch cursor
            Color(1, 0.2, 0.2, 0.8)
            Ellipse(pos=(self.target[0]-9,
                         self.target[1]-9), size=(18, 18))
            Color(1, 1, 1)
            Line(circle=(self.target[0], self.target[1], 15), width=1.5)


class LizardApp(App):
    def build(self):
        Window.clearcolor = (0.04, 0.12, 0.08, 1)
        return LizardGame()

LizardApp().run()

