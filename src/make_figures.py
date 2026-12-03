# -*- coding: utf-8 -*-
"""Рисунки для инструкции по кубику Xiaozhi."""
import os
from PIL import Image, ImageDraw, ImageFont

OUT = r"C:\Users\user\xiaozhi-manual\img"
os.makedirs(OUT, exist_ok=True)

NAVY = (31, 56, 100)
BLUE = (46, 85, 151)
GREY = (89, 89, 89)
LIGHT = (238, 243, 250)
LINE = (201, 210, 227)
WHITE = (255, 255, 255)
DARK = (32, 32, 32)
ACCENT = (14, 116, 144)


def font(size, bold=False):
    name = "segoeuib.ttf" if bold else "segoeui.ttf"
    return ImageFont.truetype(os.path.join(r"C:\Windows\Fonts", name), size)


def rrect(d, box, r, fill=None, outline=None, width=2):
    d.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)


def center(d, text, box, f, fill=DARK):
    x0, y0, x1, y1 = box
    bb = d.textbbox((0, 0), text, font=f)
    d.text((x0 + (x1 - x0 - (bb[2] - bb[0])) / 2,
            y0 + (y1 - y0 - (bb[3] - bb[1])) / 2 - bb[1]), text, font=f, fill=fill)


def wrap(d, text, f, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


# ---------------------------------------------------------------- 1. устройство
def fig_device():
    W, H = 1700, 950
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img)
    f_leg = font(30)

    # вид спереди
    x0, y0 = 330, 230
    side = 470
    rrect(d, (x0 - 26, y0 - 26, x0 + side + 26, y0 + side + 26), 30,
          fill=(236, 239, 244), outline=(190, 196, 208), width=3)
    rrect(d, (x0, y0, x0 + side, y0 + side), 18, fill=(18, 22, 30), outline=NAVY, width=3)

    # экран
    rrect(d, (x0 + 42, y0 + 42, x0 + side - 42, y0 + side - 42), 10,
          fill=(24, 32, 44), outline=(70, 82, 104), width=2)
    d.ellipse((x0 + 120, y0 + 150, x0 + 190, y0 + 220), fill=(28, 40, 56),
              outline=(120, 150, 190), width=3)
    d.ellipse((x0 + 280, y0 + 150, x0 + 350, y0 + 220), fill=(28, 40, 56),
              outline=(120, 150, 190), width=3)
    d.arc((x0 + 205, y0 + 215, x0 + 265, y0 + 265), 20, 160, fill=(120, 150, 190), width=4)

    def badge(cx, cy, num, r=26):
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=WHITE, outline=NAVY, width=3)
        center(d, str(num), (cx - r, cy - r, cx + r, cy + r), font(30, True), NAVY)

    # три кнопки на верхней грани
    bw, bh = 104, 46
    for cx, num in ((x0 + 110, 3), (x0 + 235, 1), (x0 + 360, 2)):
        rrect(d, (cx - bw // 2, y0 - 62, cx + bw // 2, y0 - 16), 12,
              fill=BLUE, outline=NAVY, width=3)
        badge(cx, y0 - 96, num)
        d.line((cx, y0 - 70, cx, y0 - 62), fill=NAVY, width=2)

    # кнопка питания слева
    rrect(d, (x0 - 66, y0 + 190, x0 - 22, y0 + 280), 12, fill=(150, 60, 50), outline=(110, 40, 32), width=3)
    badge(x0 - 108, y0 + 235, 5)
    d.line((x0 - 82, y0 + 235, x0 - 66, y0 + 235), fill=NAVY, width=2)

    # экран — подпись
    badge(x0 + side + 96, y0 + 120, 4)
    d.line((x0 + side + 70, y0 + 120, x0 + side + 30, y0 + 120), fill=NAVY, width=2)

    # легенда
    legend = [("1", "главная кнопка"), ("2", "громче"), ("3", "тише"),
              ("4", "экран"), ("5", "кнопка питания")]
    lx, ly = 300, 790
    for num, text in legend:
        d.ellipse((lx, ly, lx + 44, ly + 44), fill=NAVY)
        center(d, num, (lx, ly, lx + 44, ly + 44), font(26, True), WHITE)
        tw = d.textlength(text, font=f_leg)
        d.text((lx + 58, ly + 6), text, font=f_leg, fill=DARK)
        lx += 58 + tw + 46

    d.text((300, 880), "Схема, а не фотография. Три кнопки управления — на верхней грани, "
                       "кнопка питания — на левой боковой.", font=font(24), fill=GREY)
    img.save(os.path.join(OUT, "fig_device.png"), dpi=(300, 300))


# ---------------------------------------------------------------- 2. меню
def fig_menu():
    items = [("Ассистент", "облик и разговор"), ("Радио", "жанры, книги, релакс"),
             ("Часы", "12 циферблатов"), ("Погода", "12 городов"),
             ("Будильник", "3 будильника"), ("Таймер", "5–50 минут"),
             ("Настройки", "17 пунктов"), ("Игры", "6 игр")]
    W, H = 1500, 980
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img)
    d.text((60, 34), "Главное меню — 8 плиток", font=font(40, True), fill=NAVY)
    d.text((60, 92), "открывается двойным нажатием «+» или «−» на главном экране", font=font(26), fill=GREY)

    cw, ch, gx, gy = 620, 150, 60, 34
    x_start, y_start = 60, 160
    for i, (name, sub) in enumerate(items):
        r, c = divmod(i, 2)
        x = x_start + c * (cw + gx)
        y = y_start + r * (ch + gy)
        rrect(d, (x, y, x + cw, y + ch), 18, fill=LIGHT, outline=LINE, width=3)
        d.ellipse((x + 22, y + 22, x + 92, y + 92), fill=NAVY)
        center(d, str(i + 1), (x + 22, y + 22, x + 92, y + 92), font(30, True), WHITE)
        d.text((x + 118, y + 32), name, font=font(34, True), fill=NAVY)
        d.text((x + 118, y + 84), sub, font=font(26), fill=GREY)
    d.text((60, H - 70), "Выбор — «+» / «−», вход — верхняя кнопка, выход — удержание или двойное нажатие «+»", font=font(24), fill=GREY)
    img.save(os.path.join(OUT, "fig_menu.png"), dpi=(300, 300))


# ---------------------------------------------------------------- 3. настройки
def fig_settings():
    rows = ["Яркость: 100 %", "Громкость: 80", "Гашение: 1 мин", "Часы в простое: вкл",
            "Город: Санкт-Петербург", "Звуки: вкл", "Информация", "Перезагрузка",
            "Микрофон: вкл", "Чувствительность: 2×", "Громкость ассистента: 60",
            "Звуки сессии: вкл", "Ассистент: Глаза", "Стиль эквалайзера: Столбики",
            "Меню: Мягко", "Циферблат: минимализм", "Обновить прошивку"]
    W, H = 1100, 1180
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img)
    # корпус экрана
    rrect(d, (60, 40, 60 + 620, 40 + 1060), 26, fill=(20, 24, 32), outline=NAVY, width=4)
    d.text((96, 78), "НАСТРОЙКИ", font=font(34, True), fill=(230, 236, 246))
    y = 140
    for i, r in enumerate(rows):
        sel = i == 16
        if sel:
            rrect(d, (88, y - 8, 660, y + 40), 8, fill=(30, 92, 130))
        d.text((100, y), r, font=font(25, True if sel else False),
               fill=(255, 255, 255) if sel else (198, 208, 224))
        y += 50
    d.text((96, 1040), "громкость — выбор, клик — изменить", font=font(21), fill=(120, 134, 156))
    # пояснение
    tx = 730
    d.text((tx, 70), "Как это читать", font=font(32, True), fill=NAVY)
    notes = ["17 строк, прокрутка кнопками", "«+» и «−» — вверх и вниз", "верхняя кнопка — изменить",
             "справа показано текущее", "значение настройки", "выход — удержание «+»"]
    yy = 130
    for n in notes:
        d.ellipse((tx, yy + 10, tx + 12, yy + 22), fill=BLUE)
        for i, ln in enumerate(wrap(d, n, font(24), 320)):
            d.text((tx + 26, yy + i * 32), ln, font=font(24), fill=DARK)
        yy += 60
    rrect(d, (tx, 520, tx + 330, 780), 16, fill=LIGHT, outline=LINE, width=3)
    d.text((tx + 20, 540), "Подсветка экрана", font=font(26, True), fill=NAVY)
    for i, ln in enumerate(wrap(d, "Яркость 100 % нужна для съёмки и демонстрации, 20–40 % — для спальни.", font(23), 290)):
        d.text((tx + 20, 590 + i * 32), ln, font=font(23), fill=DARK)
    img.save(os.path.join(OUT, "fig_settings.png"), dpi=(300, 300))


# ---------------------------------------------------------------- 4. циферблаты
def fig_clocks():
    names = ["минимализм", "природа", "неон", "виджеты", "классика", "пейзаж",
             "градиент", "ночь", "сводка", "минимализм 2", "закат", "космос"]
    palettes = [(31, 56, 100), (34, 110, 72), (18, 190, 190), (72, 82, 110),
                (60, 44, 24), (46, 92, 140), (90, 60, 150), (26, 30, 52),
                (40, 60, 96), (70, 70, 70), (180, 92, 40), (52, 40, 96)]
    W, H = 1500, 1180
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img)
    d.text((60, 30), "12 циферблатов режима «Часы»", font=font(40, True), fill=NAVY)
    d.text((60, 88), "листаются кнопками «+» / «−» прямо на экране часов", font=font(26), fill=GREY)
    size, gx, gy = 300, 60, 40
    x0, y0 = 60, 160
    for i, name in enumerate(names):
        r, c = divmod(i, 4)
        x = x0 + c * (size + gx)
        y = y0 + r * (size + gy)
        col = palettes[i]
        rrect(d, (x, y, x + size, y + size), 16, fill=col, outline=LINE, width=3)
        cx, cy, rad = x + size // 2, y + size // 2, size // 2 - 42
        d.ellipse((cx - rad, cy - rad, cx + rad, cy + rad), outline=(235, 240, 250), width=4)
        for k in range(12):
            import math
            a = math.radians(k * 30 - 90)
            d.line((cx + (rad - 16) * math.cos(a), cy + (rad - 16) * math.sin(a),
                    cx + (rad - 4) * math.cos(a), cy + (rad - 4) * math.sin(a)), fill=(235, 240, 250), width=3)
        import math
        for ang, ln, wd in ((45, rad - 40, 6), (150, rad - 22, 4)):
            a = math.radians(ang - 90)
            d.line((cx, cy, cx + ln * math.cos(a), cy + ln * math.sin(a)), fill=(255, 220, 120), width=wd)
        d.ellipse((cx - 8, cy - 8, cx + 8, cy + 8), fill=(255, 220, 120))
        d.text((x + 16, y + size - 44), name, font=font(26, True), fill=(235, 240, 250))
    img.save(os.path.join(OUT, "fig_clocks.png"), dpi=(300, 300))


# ---------------------------------------------------------------- 5. wi-fi
def fig_wifi():
    W, H = 1560, 620
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img)
    d.text((60, 30), "Первое подключение к Wi-Fi", font=font(40, True), fill=NAVY)
    steps = [("1", "Кубик в режиме\nнастройки", "на экране точка доступа\nXiaozhi-XXXX"),
             ("2", "Телефон", "подключиться к этой\nточке доступа"),
             ("3", "Браузер", "открыть\n192.168.4.1"),
             ("4", "Выбрать сеть", "2.4 ГГц, ввести\nпароль"),
             ("5", "Готово", "кубик перезагрузится\nи подключится")]
    bw, gap = 250, 44
    x = 60
    for num, title, sub in steps:
        rrect(d, (x, 150, x + bw, 430), 18, fill=LIGHT, outline=LINE, width=3)
        d.ellipse((x + 20, 170, x + 80, 230), fill=NAVY)
        center(d, num, (x + 20, 170, x + 80, 230), font(28, True), WHITE)
        for i, ln in enumerate(title.split("\n")):
            d.text((x + 20, 250 + i * 34), ln, font=font(27, True), fill=NAVY)
        for i, ln in enumerate(sub.split("\n")):
            d.text((x + 20, 340 + i * 30), ln, font=font(22), fill=GREY)
        if num != "5":
            ax = x + bw + 8
            d.line((ax, 290, ax + gap - 16, 290), fill=BLUE, width=4)
            d.polygon([(ax + gap - 16, 282), (ax + gap - 2, 290), (ax + gap - 16, 298)], fill=BLUE)
        x += bw + gap
    d.text((60, 480), "Важно: кубик работает только в сетях 2.4 ГГц. Сеть 5 ГГц он не увидит.", font=font(24), fill=(150, 40, 40))
    d.text((60, 520), "Если точка доступа не появилась — нажмите верхнюю кнопку при загрузке или перезагрузите питанием.", font=font(23), fill=GREY)
    img.save(os.path.join(OUT, "fig_wifi.png"), dpi=(300, 300))


# ---------------------------------------------------------------- 6. обновление
def fig_ota():
    W, H = 1560, 640
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img)
    d.text((60, 30), "Как приходит обновление прошивки", font=font(40, True), fill=NAVY)
    steps = [("Включение", "через 60 секунд после\nстарта — проверка канала"),
             ("Проверка", "сравнение версии\nс опубликованной"),
             ("Загрузка", "3.8 МБ по Wi-Fi,\nна экране проценты"),
             ("Перезапись", "образ пишется\nво второй раздел"),
             ("Перезагрузка", "старт с новой версии,\nнастройки сохраняются")]
    bw, gap = 250, 44
    x = 60
    for i, (title, sub) in enumerate(steps):
        rrect(d, (x, 150, x + bw, 420), 18, fill=(246, 248, 252) if i % 2 else LIGHT, outline=LINE, width=3)
        d.text((x + 20, 172), title, font=font(28, True), fill=NAVY)
        for j, ln in enumerate(sub.split("\n")):
            d.text((x + 20, 240 + j * 32), ln, font=font(22), fill=GREY)
        if i < 4:
            ax = x + bw + 8
            d.line((ax, 285, ax + gap - 16, 285), fill=BLUE, width=4)
            d.polygon([(ax + gap - 16, 277), (ax + gap - 2, 285), (ax + gap - 16, 293)], fill=BLUE)
        x += bw + gap
    rrect(d, (60, 470, 1440, 590), 14, fill=(240, 246, 240), outline=(180, 200, 180), width=2)
    d.text((84, 490), "Если обновление не нужно, устройство продолжает работу — проверка ничего не меняет.", font=font(24), fill=(40, 90, 50))
    d.text((84, 530), "Ручной запуск: Настройки → «Обновить прошивку» или удержание верхней кнопки на главном экране.", font=font(24), fill=(40, 90, 50))
    img.save(os.path.join(OUT, "fig_ota.png"), dpi=(300, 300))


# ---------------------------------------------------------------- 7. нажатия
def fig_press():
    W, H = 1500, 700
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img)
    d.text((60, 30), "Три вида нажатия", font=font(40, True), fill=NAVY)
    rows = [("Короткое", "нажал и отпустил", "разговор, выбор пункта, действие", BLUE),
            ("Двойное", "два быстрых нажатия", "открыть и закрыть меню, избранное", (16, 122, 90)),
            ("Удержание", "держать около секунды", "обновление, назад, максимум громкости", (150, 80, 30))]
    y = 140
    for name, how, what, col in rows:
        rrect(d, (60, y, 1440, y + 150), 16, fill=(248, 250, 253), outline=LINE, width=2)
        d.rectangle((60, y, 74, y + 150), fill=col)
        d.text((100, y + 24), name, font=font(32, True), fill=col)
        d.text((100, y + 74), how, font=font(24), fill=GREY)
        d.text((520, y + 40), what, font=font(26), fill=DARK)
        # таймлайн
        tx = 520
        ty = y + 112
        d.line((tx, ty, tx + 420, ty), fill=(180, 190, 205), width=3)
        if name == "Короткое":
            d.rectangle((tx + 90, ty - 16, tx + 150, ty + 16), fill=col)
        elif name == "Двойное":
            d.rectangle((tx + 60, ty - 16, tx + 100, ty + 16), fill=col)
            d.rectangle((tx + 170, ty - 16, tx + 210, ty + 16), fill=col)
        else:
            d.rectangle((tx + 60, ty - 16, tx + 330, ty + 16), fill=col)
        y += 180
    img.save(os.path.join(OUT, "fig_press.png"), dpi=(300, 300))


if __name__ == "__main__":
    fig_device()
    fig_menu()
    fig_settings()
    fig_clocks()
    fig_wifi()
    fig_ota()
    fig_press()
    for f in sorted(os.listdir(OUT)):
        p = os.path.join(OUT, f)
        print(f, os.path.getsize(p) // 1024, "КБ")
