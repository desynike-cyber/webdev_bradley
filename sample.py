# import random
#
# import arcade
#
# SPRITE_SCALING = 1
# TILE_SCALING = 1
# GRID_PIXEL_SIZE = 70
# GRAVITY = 0.25
#
# DEFAULT_SCREEN_WIDTH = 15 * GRID_PIXEL_SIZE
# DEFAULT_SCREEN_HEIGHT = 10 * GRID_PIXEL_SIZE
# SCREEN_TITLE = "Dunia Permen"
#
# VIEWPORT_MARGIN = 220
#
# CAMERA_SPEED = 0.5
#
# PLAYER_MOVEMENT_SPEED = 7
# JUMP_SPEED = 10
#
# LEVELS = [
#     "level1.json",
#     "level2.json",
# ]
#
# CHOOSE_LEVEL = random.choice(LEVELS)
#
#
# class MyGame(arcade.Window):
#
#     def __init__(self, width, height, title):
#         super().__init__(width, height, title, resizable=False)
#         self.ground_list = None
#         self.meriam_list = None
#
#         self.bg_list = None
#         self.tile_map = None
#         self.fluid_list = None
#
#     def setup(self):
#         self.tile_map = arcade.load_tilemap('level1.json', scaling=TILE_SCALING)
#         self.ground_list = self.tile_map.sprite_lists["Ground"]
#         self.bg_list = self.tile_map.sprite_lists['Bg']
#         self.fluid_list = self.tile_map.sprite_lists['Fluid']
#         self.meriam_list = self.tile_map.sprite_lists['meriam']
#
#     def on_draw(self):
#         """ Render the screen. """
#         arcade.start_render()
#         self.bg_list.draw()
#         self.ground_list.draw()
#         self.fluid_list.draw()
#         self.meriam_list.draw()
#
# window = MyGame(DEFAULT_SCREEN_WIDTH, DEFAULT_SCREEN_HEIGHT, SCREEN_TITLE)
# window.setup()
# arcade.run()


import random

import arcade

TILE_SCALING = 1
GRID_PIXEL_SIZE = 70

DEFAULT_SCREEN_WIDTH = 15 * GRID_PIXEL_SIZE
DEFAULT_SCREEN_HEIGHT = 10 * GRID_PIXEL_SIZE
SCREEN_TITLE = "Dunia Permen"


LEVELS = [
    "level1.json",
    "level2.json",
]

CHOOSE_LEVEL = random.choice(LEVELS)


class MyGame(arcade.Window):

    def __init__(self, width, height, title):
        super().__init__(width, height, title, resizable=False)
        self.ground_list = None
        self.meriam_list = None

        self.bg_list = None
        self.tile_map = None
        self.fluid_list = None

    def setup(self):
        self.tile_map = arcade.load_tilemap('level1.json', scaling=TILE_SCALING)
        self.ground_list = self.tile_map.sprite_lists["Ground"]
        self.bg_list = self.tile_map.sprite_lists['Bg']
        self.fluid_list = self.tile_map.sprite_lists['Fluid']
        self.meriam_list = self.tile_map.sprite_lists['meriam']

    def on_draw(self):
        """ Render the screen. """
        arcade.start_render()
        self.bg_list.draw()
        self.ground_list.draw()
        self.fluid_list.draw()
        self.meriam_list.draw()

window = MyGame(DEFAULT_SCREEN_WIDTH, DEFAULT_SCREEN_HEIGHT, SCREEN_TITLE)
window.setup()
arcade.run()