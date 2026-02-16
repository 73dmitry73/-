"""
Файл со спрайтами. Все картинки лежат в папке SPRITES_FOLDER.

РАЗМЕРЫ (картинка растягивается под размер в level.py):
  wall.png   — стенка: узкая и высокая (в level ~40×500 px). Делай текстуру 40×200 или 80×400.
  platform.png — платформы: шире, чем выше (в level 80–120×20–25 px). Напр. 120×24 px.
  ground.png — земля: длинная полоса (в level ~1000×50 px). Напр. 200×50 или 400×100 px.

ПОДПИСЬ: имена файлов задаются переменными WALL, PLATFORM, GROUND ниже.
Меняй их, если нужны другие имена (напр. wall_brick.png, platform_wood.png).
"""

# Папка со спрайтами (рядом с main2.py)
SPRITES_FOLDER = "sprites"

# --- Боковая стенка (тупик слева). Имя файла в папке sprites/. None = цвет из level ---
WALL = "wall.png"

# --- Платформы в воздухе. None = цвет из level ---
PLATFORM = "platform.png"

# --- Земля внизу уровня. None = цвет из level ---
GROUND = "ground.png"

# --- Персонаж (игрок) ---
# Папка со спрайтами персонажа (внутри SPRITES_FOLDER)
PLAYER_FOLDER = "player"

# Один GIF для персонажа (если есть — играет всегда). Положи в sprites/player/
PLAYER_GIF = "player.gif"

# Или отдельные GIF по состояниям (в папке sprites/player/):
PLAYER_IDLE = "idle.gif"      # покой
PLAYER_WALK = "walk.gif"      # ходьба
PLAYER_TURN = "turn.gif"      # поворот
PLAYER_JUMP = "jump.gif"      # прыжок

# Словарь: тип из level (color_key) -> имя файла спрайта
SPRITES = {
    "wall": WALL,
    "platform": PLATFORM,
    "ground": GROUND,
}
