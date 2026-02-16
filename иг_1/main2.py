import os
import arcade
from constants import *
from level import LEVEL_PLATFORMS, LEVEL_COLORS, PLAYER_START
from sprites import SPRITES, SPRITES_FOLDER, PLAYER_FOLDER, PLAYER_GIF, PLAYER_IDLE, PLAYER_WALK, PLAYER_TURN, PLAYER_JUMP


class Player(arcade.TextureAnimationSprite):
    """Персонаж с GIF-анимациями: покой, ходьба, поворот, прыжок."""
    
    def __init__(self, script_dir: str):
        super().__init__()
        self.script_dir = script_dir
        self.facing_right = True  # куда смотрит (True = вправо)
        self.current_state = "idle"  # текущее состояние анимации
        
        # Загружаем GIF-анимации для каждого состояния
        self.animations = {}  # словарь: состояние -> TextureAnimation
        
        self._load_gif_animations()
        
        # Начальное состояние
        self.scale = 1.0
        if "idle" in self.animations:
            self.animation = self.animations["idle"]
        else:
            # Заглушка если спрайты не загружены
            default_sprite = arcade.SpriteSolidColor(32, 32, color=arcade.color.BLUE)
            self.texture = default_sprite.texture
    
    def _load_gif_animations(self):
        """Загружает все GIF-анимации персонажа."""
        player_dir = os.path.join(self.script_dir, SPRITES_FOLDER, PLAYER_FOLDER)
        
        # Один GIF для персонажа (играет всегда)
        if PLAYER_GIF:
            try:
                gif_path = os.path.join(player_dir, PLAYER_GIF)
                gif_sprite = arcade.load_animated_gif(gif_path)
                if hasattr(gif_sprite, 'animation') and gif_sprite.animation:
                    self.animations["idle"] = gif_sprite.animation
                    self.animations["walk"] = gif_sprite.animation
                    self.animations["turn"] = gif_sprite.animation
                    self.animations["jump"] = gif_sprite.animation
                    return  # один GIF — используем для всех состояний
            except Exception as e:
                print(f"Не найден {PLAYER_GIF}: {e}")
        
        # Покой
        try:
            idle_path = os.path.join(player_dir, PLAYER_IDLE)
            idle_sprite = arcade.load_animated_gif(idle_path)
            if hasattr(idle_sprite, 'animation') and idle_sprite.animation:
                self.animations["idle"] = idle_sprite.animation
        except Exception as e:
            print(f"Не найден {PLAYER_IDLE}: {e}")
        
        # Ходьба
        try:
            walk_path = os.path.join(player_dir, PLAYER_WALK)
            walk_sprite = arcade.load_animated_gif(walk_path)
            if hasattr(walk_sprite, 'animation') and walk_sprite.animation:
                self.animations["walk"] = walk_sprite.animation
        except Exception as e:
            print(f"Не найден {PLAYER_WALK}: {e}")
        
        # Поворот
        try:
            turn_path = os.path.join(player_dir, PLAYER_TURN)
            turn_sprite = arcade.load_animated_gif(turn_path)
            if hasattr(turn_sprite, 'animation') and turn_sprite.animation:
                self.animations["turn"] = turn_sprite.animation
        except Exception as e:
            print(f"Не найден {PLAYER_TURN}: {e}")
        
        # Прыжок
        try:
            jump_path = os.path.join(player_dir, PLAYER_JUMP)
            jump_sprite = arcade.load_animated_gif(jump_path)
            if hasattr(jump_sprite, 'animation') and jump_sprite.animation:
                self.animations["jump"] = jump_sprite.animation
        except Exception as e:
            print(f"Не найден {PLAYER_JUMP}: {e}")
    
    def _switch_animation(self, new_state: str):
        """Переключает анимацию на новое состояние."""
        if new_state == self.current_state:
            return
        
        if new_state in self.animations:
            self.animation = self.animations[new_state]
            self.current_state = new_state
            # Сбрасываем время анимации при переключении
            self._time = 0.0
    
    def update_animation(self, delta_time: float, physics_engine):
        """Обновляет анимацию в зависимости от состояния."""
        on_ground = physics_engine.can_jump() if physics_engine else False
        
        # Определяем направление взгляда
        if self.change_x > 0:
            new_facing_right = True
        elif self.change_x < 0:
            new_facing_right = False
        else:
            new_facing_right = self.facing_right
        
        # Поворот (смена направления)
        if new_facing_right != self.facing_right and self.change_x != 0:
            self.facing_right = new_facing_right
            self._switch_animation("turn")
            return
        
        # Прыжок (в воздухе)
        if not on_ground:
            self._switch_animation("jump")
            return
        
        # Ходьба (движется по земле)
        if abs(self.change_x) > 0.1:
            self._switch_animation("walk")
        else:
            # Покой (стоит)
            self._switch_animation("idle")
        
        # Отражаем текстуру если смотрит влево (через scale_x)
        if not self.facing_right:
            self.scale_x = -abs(self.scale)
        else:
            self.scale_x = abs(self.scale)


class GameView(arcade.View):
    def __init__(self):
        super().__init__()
        self.scene = None
        self.player = None
        self.physics_engine = None
        self.gif_list = arcade.SpriteList()
        self.gif_sprite = None
        self.left_key_down = False
        self.right_key_down = False

        # Загрузка фона m2.gif
        try:
            script_dir = os.path.dirname(os.path.abspath(__file__))
            gif_path = os.path.join(script_dir, "m2.gif")
            self.gif_sprite = arcade.load_animated_gif(gif_path)
            self.gif_sprite.width = SCREEN_WIDTH
            self.gif_sprite.height = SCREEN_HEIGHT
            self.gif_sprite.center_x = SCREEN_WIDTH / 2
            self.gif_sprite.center_y = SCREEN_HEIGHT / 2
            self.gif_list.append(self.gif_sprite)
        except Exception as e:
            print(f"Ошибка загрузки m2.gif: {e}")

    def on_show_view(self):
        arcade.set_background_color(arcade.color.SKY_BLUE)

    def setup(self):
        self.scene = arcade.Scene()
        script_dir = os.path.dirname(os.path.abspath(__file__))

        # Игрок с GIF-анимациями (позиция из level.py)
        self.player = Player(script_dir)
        self.player.center_x, self.player.center_y = PLAYER_START
        self.scene.add_sprite("Player", self.player)
        
        # SpriteList для обновления анимации персонажа
        self.player_animation_list = arcade.SpriteList()
        self.player_animation_list.append(self.player)

        # Платформы из level.py. Спрайты (стенка / платформы / земля) — из sprites.py
        script_dir = os.path.dirname(os.path.abspath(__file__))
        platforms = arcade.SpriteList(use_spatial_hash=True)
        for center_x, center_y, width, height, color_key in LEVEL_PLATFORMS:
            image_file = SPRITES.get(color_key) if isinstance(SPRITES.get(color_key), str) else None
            if image_file:
                path = os.path.join(script_dir, SPRITES_FOLDER, image_file)
                try:
                    plat = arcade.Sprite(path)
                    plat.width = width
                    plat.height = height
                except Exception:
                    plat = arcade.SpriteSolidColor(
                        width, height, color=LEVEL_COLORS.get(color_key, arcade.color.GRAY)
                    )
            else:
                plat = arcade.SpriteSolidColor(
                    width, height, color=LEVEL_COLORS.get(color_key, arcade.color.GRAY)
                )
            plat.center_x = center_x
            plat.center_y = center_y
            platforms.append(plat)
        self.scene.add_sprite_list("Platforms", sprite_list=platforms)

        # Физика платформера
        self.physics_engine = arcade.PhysicsEnginePlatformer(
            self.player,
            walls=self.scene["Platforms"],
            gravity_constant=GRAVITY,
        )

    def on_update(self, delta_time: float):
        if self.gif_list:
            self.gif_list.update_animation(delta_time)
        if self.physics_engine:
            self.player.change_x = 0
            if self.left_key_down and not self.right_key_down:
                self.player.change_x = -PLAYER_MOVEMENT_SPEED
            elif self.right_key_down and not self.left_key_down:
                self.player.change_x = PLAYER_MOVEMENT_SPEED
            self.physics_engine.update()
            # Обновляем анимацию персонажа (GIF)
            if isinstance(self.player, Player):
                self.player.update_animation(delta_time, self.physics_engine)
                # Обновляем кадры GIF-анимации через SpriteList
                if hasattr(self, 'player_animation_list'):
                    self.player_animation_list.update_animation(delta_time)

    def on_draw(self):
        self.clear()
        if len(self.gif_list) > 0:
            self.gif_list.draw()
        if self.scene:
            self.scene.draw()

    def on_key_press(self, key: int, modifiers: int):
        if key in (arcade.key.LEFT, arcade.key.A):
            self.left_key_down = True
        elif key in (arcade.key.RIGHT, arcade.key.D):
            self.right_key_down = True
        elif key in (arcade.key.UP, arcade.key.W, arcade.key.SPACE):
            if self.physics_engine and self.physics_engine.can_jump():
                self.player.change_y = PLAYER_JUMP_SPEED

    def on_key_release(self, key: int, modifiers: int):
        if key in (arcade.key.LEFT, arcade.key.A):
            self.left_key_down = False
        elif key in (arcade.key.RIGHT, arcade.key.D):
            self.right_key_down = False
