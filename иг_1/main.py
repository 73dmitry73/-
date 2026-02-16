import os
import arcade
from constants import *
from main2 import GameView

class GifView(arcade.View):
    def __init__(self):
        super().__init__()
        self.gif_list = arcade.SpriteList()
        self.animated_gif = None
        
        self.error_text = arcade.Text("GIF НЕ НАЙДЕН", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2,
                                      arcade.color.RED, 30, anchor_x="center", anchor_y="center")

        try:
            script_dir = os.path.dirname(os.path.abspath(__file__))
            gif_path = os.path.join(script_dir, "my_animation.gif")

            # load_animated_gif возвращает готовый TextureAnimationSprite
            self.animated_gif = arcade.load_animated_gif(gif_path)
            self.animated_gif.width = SCREEN_WIDTH
            self.animated_gif.height = SCREEN_HEIGHT
            self.animated_gif.center_x = SCREEN_WIDTH / 2
            self.animated_gif.center_y = SCREEN_HEIGHT / 2

            self.gif_list.append(self.animated_gif)
        except Exception as e:
            print(f"Ошибка загрузки GIF: {e}")

    def on_show_view(self):
        arcade.set_background_color(arcade.color.BLACK)

    def on_update(self, delta_time: float):
        if self.gif_list:
            self.gif_list.update_animation(delta_time)

    def on_draw(self):
        self.clear()
        
        if len(self.gif_list) > 0:
            self.gif_list.draw()
        else:
            self.error_text.draw()

    def on_mouse_press(self, x, y, button, modifiers):
        # Клик мыши — переход к экрану из main2
        game_view = GameView()
        game_view.setup()
        self.window.show_view(game_view)


if __name__ == "__main__":
    window = arcade.Window(SCREEN_WIDTH, SCREEN_HEIGHT, "GIF")
    window.show_view(GifView())
    arcade.run()
