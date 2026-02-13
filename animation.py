import arcade


class MyGame(arcade.Window):

    def __init__(self, width, height, title):
        super().__init__(width, height, title)

        arcade.set_background_color(arcade.color.ASH_GREY)

        self.ball_x = 50
        self.ball_y = 50

        self.change_x = 200   # pixel per detik
        self.change_y = 0

    def on_draw(self):
        self.clear()
        arcade.draw_circle_filled(
            self.ball_x,
            self.ball_y,
            15,
            arcade.color.AUBURN
        )

    def on_update(self, delta_time):
        self.ball_x += self.change_x * delta_time
        self.ball_y += self.change_y * delta_time


def main():
    MyGame(640, 480, "Drawing Example")
    arcade.run()


main()
