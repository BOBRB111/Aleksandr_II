import pygame  # основная библиотека для создания игр
import sys  # системная библиотека для корректного выхода из программы
import os  # библиотека для работы с путями файлов и директориями

# Инициализация Pygame - настраивает все внутренние компоненты
pygame.init()
# Инициализация звука - отдельная команда для аудио системы
pygame.mixer.init()

# Настройка окна игры
screen_width = 800  # ширина окна в пикселях
screen_height = 600  # высота окна в пикселях

# Создаем окно и получаем поверхность для рисования
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Работа с изображениями в Pygame")

# Определение цветов в формате RGB (Красный, Зеленый, Синий)
WHITE = (255, 255, 255)  # белый цвет
BLACK = (0, 0, 0)  # черный цвет
YELLOW = (255, 255, 0)  # желтый цвет
BLUE = (0, 0, 255)  # синий цвет
RED = (255, 0, 0)  # красный цвет


# ===========================================
# 1. ФУНКЦИЯ ДЛЯ БЕЗОПАСНОЙ ЗАГРУЗКИ ИЗОБРАЖЕНИЙ
# ===========================================
def load_image(filename, size=None):
    try:
        # Используем абсолютный путь от текущего файла
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        image_path = os.path.join(BASE_DIR, filename)

        print(f"Ищу: {image_path}")  # покажет реальный путь

        image = pygame.image.load(image_path)

        if size:
            image = pygame.transform.scale(image, size)

        return image
    except pygame.error as e:
        print(f"Не удалось загрузить {filename}: {e}")
        return None
    except FileNotFoundError as e:
        print(f"Файл не найден: {e}")
        return None


# ===========================================
# 2. СОЗДАНИЕ ПРОСТОГО ИЗОБРАЖЕНИЯ ПРОГРАММНО
# ===========================================
def create_placeholder_image(width, height, color, text=""):
    """
    Создает простое изображение программно с заливкой и текстом
    Это нужно, если реальные файлы изображений не найдены

    Параметры:
    width, height - размеры изображения
    color - цвет заливки в формате RGB
    text - текст для отображения на изображении

    Возвращает:
    pygame.Surface - созданное изображение
    """
    # Создаем новую поверхность (поверхность = холст для рисования)
    surface = pygame.Surface((width, height))
    # Заливаем поверхность указанным цветом
    surface.fill(color)

    # Если нужно добавить текст
    if text:
        # Создаем шрифт размером 36 пикселей
        font = pygame.font.Font(None, 36)
        # Рендерим текст (превращаем в изображение)
        text_surface = font.render(text, True, WHITE)
        # Вычисляем позицию текста (центр изображения)
        text_rect = text_surface.get_rect(center=(width // 2, height // 2))
        # Рисуем текст на поверхности
        surface.blit(text_surface, text_rect)

    return surface


# ===========================================
# 3. ЗАГРУЗКА ИЗОБРАЖЕНИЙ (С ЗАГУШКАМИ)
# ===========================================
# Пытаемся загрузить реальные изображения из файлов
# Если файлы не найдены, будем использовать программно созданные заглушки
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
player_image = load_image(os.path.join(BASE_DIR, "other", "images", "ninja_warrior.png"), (64, 64))
enemy_image = load_image(os.path.join(BASE_DIR, "other", "images", "enemy.png"), (48, 48))
background_image = load_image(os.path.join(BASE_DIR, "other", "images", "bg.png"), (800, 600))

# Если реальные изображения не загрузились, создаем программные заглушки
if player_image is None:
    # Создаем синий квадрат с текстом "Игрок"
    player_image = (64, 64, BLUE, "Игрок")

if enemy_image is None:
    # Создаем красный квадрат с текстом "Враг"
    enemy_image = create_placeholder_image(48, 48, RED, "Враг")

if background_image is None:
    # Создаем серый фон с текстом "Фон"
    background_image = create_placeholder_image(800, 600, (200, 200, 200), "Фон")
# ===========================================
# 4. СОЗДАНИЕ ДОПОЛНИТЕЛЬНЫХ ИЗОБРАЖЕНИЙ ПРОГРАММНО
# ===========================================

# Создаем изображение звезды (желтый квадрат со звездочкой)
star_image = create_placeholder_image(32, 32, YELLOW, "★")

# Создаем изображение сердца (розовый квадрат с сердечком)
heart_image = create_placeholder_image(30, 30, (255, 0, 100), "♥️")


# ===========================================
# 7. РАБОТА СО ЗВУКОМ И МУЗЫКОЙ
# ===========================================

# Функция для безопасной загрузки звука
def load_sound(filename):
    """
    Безопасно загружает звуковой файл

    Параметры:
    filename - имя файла звука

    Возвращает:
    pygame.mixer.Sound - загруженный звук
    None - если звук не найден
    """
    try:
        # Получаем путь к директории, где находится скрипт
        current_dir = os.path.dirname(os.path.abspath(__file__))
        # Создаем полный путь к файлу звука
        sound_path = os.path.join(current_dir, filename)

        # Загружаем звуковой файл
        sound = pygame.mixer.Sound(sound_path)
        return sound
    except pygame.error as e:
        print(f"Не удалось загрузить звук {filename}: {e}")
        return None


# Функция для безопасной загрузки и воспроизведения музыки
def load_and_play_music(filename, loops=-1):
    """
    Загружает и воспроизводит фоновую музыку

    Параметры:
    filename - имя файла музыки
    loops - количество повторений (-1 = бесконечно)
    """
    try:
        # Получаем путь к директории, где находится скрипт
        current_dir = os.path.dirname(os.path.abspath(__file__))
        # Создаем полный путь к файлу музыки
        music_path = os.path.join(current_dir, filename)

        # Загружаем музыку
        pygame.mixer.music.load(music_path)
        # Воспроизводим музыку
        pygame.mixer.music.play(loops)
        return True
    except pygame.error as e:
        print(f"Не удалось загрузить музыку {filename}: {e}")
        return False


# Загружаем звуковые эффекты (если файлы есть)
sound_pickup = load_sound(os.path.join(BASE_DIR, "other", "sounds", "lands-of-wonder.mp3"))
sound_jump = load_sound(os.path.join(BASE_DIR, "other", "sounds", "FinishMelody.mp3"))
sound_hit = load_sound(os.path.join(BASE_DIR, "other", "sounds", "73750_1015240.mp3"))
# звук столкновения

# Загружаем фоновую музыку (если файл есть)
# Попробуем загрузить музыку, если не получится - будем работать без неё
music_loaded = load_and_play_music(os.path.join(BASE_DIR, "other", "sounds", "MainThemeFlappyBirds.mp3"))

# Устанавливаем громкость звуков (0.0 = тишина, 1.0 = максимальная громкость)
if sound_pickup:
    sound_pickup.set_volume(0.5)  # 50% громкости
if sound_jump:
    sound_jump.set_volume(0.7)  # 70% громкости
if sound_hit:
    sound_hit.set_volume(0.6)  # 60% громкости

# Устанавливаем громкость фоновой музыки
pygame.mixer.music.set_volume(0.3)  # 30% громкости




