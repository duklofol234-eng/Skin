from PIL import Image

# Создаём прозрачный холст 64x64 (стандарт Minecraft Bedrock / Java Slim & Classic)
img = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
px = img.load()

# Палитра
SKIN = (228, 198, 178, 255)
SKIN_SHADOW = (198, 168, 148, 255)
BAG = (130, 118, 138, 255)        # Мешки под глазами
EYE_WHITE = (230, 230, 235, 255)
EYE_DARK = (25, 22, 32, 255)      # Тёмные глаза

HAIR = (18, 18, 22, 255)          # Чёрные волосы
HAIR_LIGHT = (34, 34, 42, 255)
STAR = (255, 255, 255, 255)       # Белые точки-звёзды

SCARF = (12, 12, 15, 255)         # Чёрный шарф
SCARF_DARK = (28, 28, 34, 255)

JACKET = (26, 26, 30, 255)        # Чёрная ветровка
JACKET_ZIP = (55, 55, 62, 255)    # Контраст / складки ветровки
SHIRT = (242, 242, 246, 255)      # Белая футболка

PANTS = (20, 20, 24, 255)         # Чёрные штаны
PANTS_SHADE = (35, 35, 40, 255)

SHOE = (245, 245, 248, 255)       # Белые кроссовки
SHOE_SOLE = (185, 185, 195, 255)  # Подошва

def fill_rect(x, y, w, h, color):
    for dx in range(w):
        for dy in range(h):
            px[x + dx, y + dy] = color

# ================== ГОЛОВА (базовый слой) ==================
# Лицо (8,8 -> 16,16)
fill_rect(8, 8, 8, 8, SKIN)
# Волосы на лбу и по бокам
fill_rect(8, 8, 8, 2, HAIR)
fill_rect(8, 10, 1, 2, HAIR)
fill_rect(15, 10, 1, 2, HAIR)
# Чёлка со звёздами
px[9, 9] = STAR
px[13, 8] = STAR
px[11, 9] = HAIR_LIGHT

# Глаза (тёмные) и мешки под глазами
px[9, 12] = EYE_WHITE; px[10, 12] = EYE_DARK
px[13, 12] = EYE_DARK; px[14, 12] = EYE_WHITE
# Мешки под глазами
px[9, 13] = BAG; px[10, 13] = BAG
px[13, 13] = BAG; px[14, 13] = BAG
# Лёгкая тень рта
px[11, 14] = SKIN_SHADOW; px[12, 14] = SKIN_SHADOW

# Верх головы (8,0 -> 16,8)
fill_rect(8, 0, 8, 8, HAIR)
for sx, sy in [(9, 2), (12, 1), (14, 4), (10, 5), (13, 6)]:
    px[sx, sy] = STAR

# Затылок (24,8 -> 32,16)
fill_rect(24, 8, 8, 8, HAIR)
for sx, sy in [(25, 10), (28, 9), (30, 12), (26, 14)]:
    px[sx, sy] = STAR

# Правый и левый бок головы (0,8 -> 8,16) и (16,8 -> 24,16)
fill_rect(0, 8, 8, 8, HAIR)
fill_rect(16, 8, 8, 8, HAIR)
for sx, sy in [(2, 10), (5, 12), (18, 9), (21, 13)]:
    px[sx, sy] = STAR

# Низ головы (16,0 -> 24,8)
fill_rect(16, 0, 8, 8, SKIN_SHADOW)

# ================== ШАРФ (второй слой на голове, нижний край) ==================
# Перед (40,8 -> 48,16), низ 2 ряда
fill_rect(40, 14, 8, 2, SCARF)
fill_rect(41, 15, 6, 1, SCARF_DARK)
# Бока и сзади
fill_rect(32, 14, 8, 2, SCARF)
fill_rect(48, 14, 8, 2, SCARF)
fill_rect(56, 14, 8, 2, SCARF)

# Второй слой волос (лёгкий объём сверху)
fill_rect(40, 0, 8, 8, HAIR)
px[41, 2] = STAR; px[45, 5] = STAR; px[43, 1] = STAR

# ================== ТЕЛО (ветровка + белая футболка + шарф) ==================
# Перед торса (20,20 -> 28,32)
fill_rect(20, 20, 8, 12, JACKET)
# Белая футболка по центру
fill_rect(23, 21, 2, 10, SHIRT)
# Внутренние края ветровки
fill_rect(22, 20, 1, 12, JACKET_ZIP)
fill_rect(25, 20, 1, 12, JACKET_ZIP)
# Шарф на груди (воротник)
fill_rect(20, 20, 8, 2, SCARF)
px[21, 22] = SCARF; px[22, 22] = SCARF; px[22, 23] = SCARF_DARK

# Спина торса (32,20 -> 40,32)
fill_rect(32, 20, 8, 12, JACKET)
fill_rect(32, 20, 8, 2, SCARF)
# Бока торса (16,20 -> 20,32) и (28,20 -> 32,32)
fill_rect(16, 20, 4, 12, JACKET)
fill_rect(28, 20, 4, 12, JACKET)
# Плечи/верх (20,16 -> 28,20) и низ (28,16 -> 36,20)
fill_rect(20, 16, 8, 4, SCARF)
fill_rect(28, 16, 8, 4, JACKET)

# ================== РУКИ (Классический 4px) ==================
# Правая рука (40,20 -> 56,32)
fill_rect(40, 20, 16, 10, JACKET)
fill_rect(40, 30, 16, 2, SKIN)      # Кисти рук
fill_rect(44, 16, 4, 4, JACKET)     # Плечо
fill_rect(48, 16, 4, 4, SKIN)       # Ладонь снизу

# Левая рука (32,52 -> 48,64)
fill_rect(32, 52, 16, 10, JACKET)
fill_rect(32, 62, 16, 2, SKIN)
fill_rect(36, 48, 4, 4, JACKET)
fill_rect(40, 48, 4, 4, SKIN)

# ================== НОГИ (чёрные штаны + белые кроссовки) ==================
# Правая нога (0,20 -> 16,32)
fill_rect(0, 20, 16, 9, PANTS)
fill_rect(0, 29, 16, 2, SHOE)       # Белые кроссовки
fill_rect(0, 31, 16, 1, SHOE_SOLE)  # Подошва
fill_rect(4, 16, 4, 4, PANTS)
fill_rect(8, 16, 4, 4, SHOE_SOLE)

# Левая нога (16,52 -> 32,64)
fill_rect(16, 52, 16, 9, PANTS)
fill_rect(16, 61, 16, 2, SHOE)
fill_rect(16, 63, 16, 1, SHOE_SOLE)
fill_rect(20, 48, 4, 4, PANTS)
fill_rect(24, 48, 4, 4, SHOE_SOLE)

img.save("star_boy_skin.png")
print("Готово! Скин сохранён как star_boy_skin.png (64x64)")
