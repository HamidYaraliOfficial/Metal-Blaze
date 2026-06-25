import sys
import math
import random
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QComboBox, QFrame, QSizePolicy
)
from PyQt6.QtCore import Qt, QTimer, QRectF, QPointF, QRect
from PyQt6.QtGui import (
    QPainter, QColor, QLinearGradient, QRadialGradient,
    QPainterPath, QFont, QPen, QBrush, QPolygonF, QTransform, QPixmap
)

# ─────────────────────────────────────────────────────────────────────────────
THEMES = {
    "dark": {
        "bg": "#0d1117", "panel_bg": "#161b22", "panel_border": "#30363d",
        "sky_top": "#0a0a1a", "sky_bot": "#1a1a3a",
        "ground": "#1a1200", "ground_dark": "#0d0900",
        "platform": "#3d2b1f", "platform_top": "#5c3d2e",
        "platform_edge": "#7a4f3a",
        "text_primary": "#e6edf3", "text_secondary": "#8b949e",
        "text_score": "#58a6ff", "text_accent": "#3fb950",
        "btn_start": "#238636", "btn_start_h": "#2ea043",
        "btn_pause": "#9e6a03", "btn_pause_h": "#bb8009",
        "btn_restart": "#da3633", "btn_restart_h": "#f85149",
        "btn_text": "#ffffff", "separator": "#30363d",
        "combo_bg": "#21262d", "combo_text": "#e6edf3",
        "player_body": "#4a9eff", "player_armor": "#1f5fa8",
        "player_helmet": "#58a6ff", "player_gun": "#8b949e",
        "player_boot": "#5c3d2e", "player_skin": "#f0c080",
        "bullet_player": "#ffff00", "bullet_enemy": "#ff4444",
        "enemy1_body": "#8b2020", "enemy1_armor": "#5c1414",
        "enemy2_body": "#206b20", "enemy2_armor": "#144014",
        "enemy3_body": "#6b206b", "enemy3_armor": "#3d0f3d",
        "boss_body": "#8b4513", "boss_armor": "#5c2d0a",
        "explosion": ["#ff6600","#ff9900","#ffcc00","#ff3300","#ffffff"],
        "blood": "#cc2200",
        "hp_bg": "#2d1010", "hp_fill": "#cc2200", "hp_border": "#ff4444",
        "mp_bg": "#0d1a2d", "mp_fill": "#0066cc", "mp_border": "#4499ff",
        "xp_bg": "#1a1a0d", "xp_fill": "#aacc00", "xp_border": "#ccff00",
        "hud_bg": "#161b22cc", "overlay": "#000000cc",
        "star": "#ffffff", "cloud": "#1a1a2e",
        "mountain": "#1a0f0a", "tree_trunk": "#3d2b1f", "tree_leaf": "#1a3d1a",
        "ladder": "#8b6914", "crate": "#8b6914", "crate_dark": "#5c4510",
        "coin": "#ffd700", "gem": "#00ccff",
        "water": "#001a33", "lava": "#cc2200",
    },
    "light": {
        "bg": "#f0f4f8", "panel_bg": "#ffffff", "panel_border": "#d0d7de",
        "sky_top": "#87ceeb", "sky_bot": "#c8e6f7",
        "ground": "#5c3d1e", "ground_dark": "#3d2710",
        "platform": "#a0724a", "platform_top": "#c89060",
        "platform_edge": "#daa870",
        "text_primary": "#24292f", "text_secondary": "#57606a",
        "text_score": "#0969da", "text_accent": "#1a7f37",
        "btn_start": "#2da44e", "btn_start_h": "#2c974b",
        "btn_pause": "#bf8700", "btn_pause_h": "#9a6700",
        "btn_restart": "#cf222e", "btn_restart_h": "#a40e26",
        "btn_text": "#ffffff", "separator": "#d0d7de",
        "combo_bg": "#f6f8fa", "combo_text": "#24292f",
        "player_body": "#2060c0", "player_armor": "#1040a0",
        "player_helmet": "#4080e0", "player_gun": "#606060",
        "player_boot": "#4a2010", "player_skin": "#e0a060",
        "bullet_player": "#ffcc00", "bullet_enemy": "#cc0000",
        "enemy1_body": "#cc3333", "enemy1_armor": "#991111",
        "enemy2_body": "#228822", "enemy2_armor": "#115511",
        "enemy3_body": "#882288", "enemy3_armor": "#551155",
        "boss_body": "#cc6622", "boss_armor": "#994411",
        "explosion": ["#ff8800","#ffaa00","#ffdd00","#ff5500","#ffffff"],
        "blood": "#dd2200",
        "hp_bg": "#f0d0d0", "hp_fill": "#dd2200", "hp_border": "#ff4444",
        "mp_bg": "#d0e0f0", "mp_fill": "#0066cc", "mp_border": "#4499ff",
        "xp_bg": "#e8f0d0", "xp_fill": "#88aa00", "xp_border": "#aacc00",
        "hud_bg": "#ffffffcc", "overlay": "#00000099",
        "star": "#ffeeaa", "cloud": "#ffffff",
        "mountain": "#8b6040", "tree_trunk": "#6b4020", "tree_leaf": "#228b22",
        "ladder": "#c8a020", "crate": "#c89040", "crate_dark": "#8b6020",
        "coin": "#ffd700", "gem": "#00aaff",
        "water": "#0044aa", "lava": "#ff4400",
    }
}

TR = {
    "en": {
        "title": "Metal Blaze", "start": "Start Game", "pause": "Pause",
        "resume": "Resume", "restart": "Restart", "theme": "Theme",
        "language": "Language", "dark": "Dark", "light": "Light",
        "score": "Score", "level": "Level", "lives": "Lives",
        "hp": "HP", "mp": "MP", "xp": "XP", "ammo": "Ammo",
        "fps": "FPS", "game_over": "GAME OVER", "paused": "PAUSED",
        "press_start": "Press Start to Play", "level_up": "LEVEL UP!",
        "boss": "BOSS!", "controls": "A/D:Move  W:Jump  Space:Shoot  S:Duck",
        "controls2": "Shift:Run  Q:Grenade  E:Special",
        "victory": "VICTORY!", "wave": "Wave",
        "enemies": "Enemies", "kills": "Kills",
        "combo": "COMBO", "perfect": "PERFECT!",
    },
    "zh": {
        "title": "金属烈焰", "start": "开始游戏", "pause": "暂停",
        "resume": "继续", "restart": "重新开始", "theme": "主题",
        "language": "语言", "dark": "深色", "light": "浅色",
        "score": "分数", "level": "关卡", "lives": "生命",
        "hp": "血量", "mp": "法力", "xp": "经验", "ammo": "弹药",
        "fps": "帧率", "game_over": "游戏结束", "paused": "已暂停",
        "press_start": "按开始游戏", "level_up": "升级!",
        "boss": "头目!", "controls": "A/D:移动  W:跳跃  空格:射击  S:蹲下",
        "controls2": "Shift:奔跑  Q:手榴弹  E:特技",
        "victory": "胜利!", "wave": "波次",
        "enemies": "敌人", "kills": "击杀",
        "combo": "连击", "perfect": "完美!",
    },
    "fa": {
        "title": "شعله فلزی", "start": "شروع بازی", "pause": "مکث",
        "resume": "ادامه", "restart": "شروع مجدد", "theme": "تم",
        "language": "زبان", "dark": "تاریک", "light": "روشن",
        "score": "امتیاز", "level": "سطح", "lives": "جان",
        "hp": "سلامتی", "mp": "انرژی", "xp": "تجربه", "ammo": "گلوله",
        "fps": "فریم", "game_over": "بازی تمام شد", "paused": "متوقف",
        "press_start": "شروع را بزنید", "level_up": "ارتقا!",
        "boss": "رئیس!", "controls": "A/D:حرکت  W:پرش  فضا:شلیک  S:خم",
        "controls2": "Shift:دویدن  Q:نارنجک  E:ویژه",
        "victory": "پیروزی!", "wave": "موج",
        "enemies": "دشمنان", "kills": "کشته",
        "combo": "ترکیب", "perfect": "عالی!",
    }
}

# ─────────────────────────────────────────────────────────────────────────────
# CONSTANTS
GRAVITY = 0.55
PLAYER_SPEED = 3.2
RUN_SPEED = 5.5
JUMP_VEL = -13.0
BULLET_SPEED = 12
ENEMY_BULLET_SPEED = 5
GRENADE_VEL = 8

# ─────────────────────────────────────────────────────────────────────────────
class Particle:
    def __init__(self, x, y, color, vx=0, vy=0, size=5, life=1.0, grav=0.1, decay=0.04):
        self.x, self.y = x, y
        self.vx = vx + random.uniform(-2, 2)
        self.vy = vy + random.uniform(-3, 1)
        self.size = size
        self.life = life
        self.color = color
        self.grav = grav
        self.decay = decay + random.uniform(0, 0.03)

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vy += self.grav
        self.vx *= 0.94
        self.life -= self.decay

    def draw(self, p):
        if self.life <= 0:
            return
        c = QColor(self.color)
        c.setAlpha(int(self.life * 230))
        s = max(1, self.size * self.life)
        p.setBrush(QBrush(c))
        p.setPen(Qt.PenStyle.NoPen)
        p.drawEllipse(QRectF(self.x - s/2, self.y - s/2, s, s))


class FloatText:
    def __init__(self, x, y, text, color="#ffff00", size=14):
        self.x, self.y = float(x), float(y)
        self.text = text
        self.color = color
        self.size = size
        self.life = 1.2
        self.vy = -1.8

    def update(self):
        self.y += self.vy
        self.vy *= 0.95
        self.life -= 0.025

    def draw(self, p):
        if self.life <= 0:
            return
        c = QColor(self.color)
        c.setAlpha(int(min(1.0, self.life) * 240))
        f = QFont("Arial", self.size, QFont.Weight.Bold)
        p.setFont(f)
        p.setPen(c)
        p.drawText(QPointF(self.x, self.y), self.text)


# ─────────────────────────────────────────────────────────────────────────────
class Bullet:
    def __init__(self, x, y, vx, vy, is_player, color="#ffff00", size=6):
        self.x, self.y = float(x), float(y)
        self.vx, self.vy = float(vx), float(vy)
        self.is_player = is_player
        self.color = color
        self.size = size
        self.alive = True
        self.pierce = False
        self.damage = 20 if is_player else 10

    def update(self, platforms, world_w, world_h):
        self.x += self.vx
        self.y += self.vy
        self.vy += 0.08
        if self.x < -20 or self.x > world_w + 20 or self.y < -50 or self.y > world_h + 20:
            self.alive = False
            return
        for plat in platforms:
            if plat.collides_bullet(self.x, self.y):
                if not self.pierce:
                    self.alive = False
                return

    def draw(self, p, ox, oy):
        if not self.alive:
            return
        sx, sy = self.x - ox, self.y - oy
        c = QColor(self.color)
        p.setBrush(QBrush(c))
        p.setPen(Qt.PenStyle.NoPen)
        # Glow
        gc = QColor(self.color)
        gc.setAlpha(80)
        p.setBrush(QBrush(gc))
        p.drawEllipse(QRectF(sx - self.size, sy - self.size/2, self.size*2, self.size))
        p.setBrush(QBrush(c))
        p.drawEllipse(QRectF(sx - self.size/2, sy - self.size/4, self.size, self.size/2))
        # Spark trail
        tc = QColor(255, 255, 200, 140)
        p.setBrush(QBrush(tc))
        p.drawEllipse(QRectF(sx - self.vx - self.size/3, sy - self.vy/2,
                              self.size*0.7, self.size*0.4))


class Grenade:
    def __init__(self, x, y, vx, vy):
        self.x, self.y = float(x), float(y)
        self.vx, self.vy = float(vx), float(vy)
        self.alive = True
        self.timer = 150
        self.bounces = 0

    def update(self, platforms, world_h):
        self.x += self.vx
        self.y += self.vy
        self.vy += GRAVITY * 0.7
        self.vx *= 0.99
        self.timer -= 1
        if self.timer <= 0:
            self.alive = False
        for plat in platforms:
            if plat.rect.bottom() >= self.y >= plat.rect.top() and \
               plat.rect.left() <= self.x <= plat.rect.right():
                self.vy = -self.vy * 0.5
                self.vx *= 0.7
                self.bounces += 1
        if self.y > world_h:
            self.alive = False

    def draw(self, p, ox, oy):
        if not self.alive:
            return
        sx, sy = self.x - ox, self.y - oy
        p.setBrush(QBrush(QColor("#445544")))
        p.setPen(QPen(QColor("#88aa88"), 1))
        p.drawEllipse(QRectF(sx - 5, sy - 6, 10, 12))
        p.setBrush(QBrush(QColor("#cc8800")))
        p.setPen(Qt.PenStyle.NoPen)
        p.drawEllipse(QRectF(sx - 2, sy - 9, 4, 4))
        if self.timer < 60 and self.timer % 10 < 5:
            gc = QColor(255, 80, 0, 160)
            p.setBrush(QBrush(gc))
            p.drawEllipse(QRectF(sx - 4, sy - 4, 8, 8))


# ─────────────────────────────────────────────────────────────────────────────
class Platform:
    def __init__(self, x, y, w, h, ptype="solid", theme=None):
        self.rect = QRectF(x, y, w, h)
        self.ptype = ptype
        self.theme = theme or {}
        self.anim = 0

    def collides_bullet(self, bx, by):
        return (self.rect.left() <= bx <= self.rect.right() and
                self.rect.top() <= by <= self.rect.bottom())

    def collides_entity(self, ex, ey, ew, eh):
        er = QRectF(ex - ew/2, ey - eh, ew, eh)
        return self.rect.intersects(er)

    def get_top(self):
        return self.rect.top()

    def draw(self, p, ox, oy, theme):
        self.anim = (self.anim + 1) % 120
        sx = self.rect.x() - ox
        sy = self.rect.y() - oy
        sw = self.rect.width()
        sh = self.rect.height()

        if self.ptype == "solid":
            # Body
            grad = QLinearGradient(sx, sy, sx, sy + sh)
            grad.setColorAt(0, QColor(theme["platform_top"]))
            grad.setColorAt(0.3, QColor(theme["platform"]))
            grad.setColorAt(1, QColor(theme["ground_dark"]))
            p.setBrush(QBrush(grad))
            p.setPen(Qt.PenStyle.NoPen)
            p.drawRect(QRectF(sx, sy, sw, sh))
            # Top edge
            p.setBrush(QBrush(QColor(theme["platform_edge"])))
            p.drawRect(QRectF(sx, sy, sw, 4))
            # Texture lines
            p.setPen(QPen(QColor(theme["ground_dark"]), 1))
            for tx in range(0, int(sw), 20):
                p.drawLine(QPointF(sx + tx, sy + 4), QPointF(sx + tx, sy + sh))
        elif self.ptype == "water":
            grad = QLinearGradient(sx, sy, sx, sy + sh)
            grad.setColorAt(0, QColor(theme["water"]).lighter(120))
            grad.setColorAt(1, QColor(theme["water"]))
            p.setBrush(QBrush(grad))
            p.setPen(Qt.PenStyle.NoPen)
            p.drawRect(QRectF(sx, sy, sw, sh))
            # Wave
            wave_path = QPainterPath()
            wave_path.moveTo(sx, sy)
            step = max(8, sw / 12)
            i = 0
            cx2 = sx
            while cx2 < sx + sw:
                wave_path.cubicTo(
                    cx2 + step/3, sy - 4 + 4 * math.sin(self.anim * 0.1 + i),
                    cx2 + step*2/3, sy + 4 + 4 * math.sin(self.anim * 0.1 + i + 1),
                    cx2 + step, sy
                )
                cx2 += step
                i += 1
            wave_path.lineTo(sx + sw, sy + sh)
            wave_path.lineTo(sx, sy + sh)
            wave_path.closeSubpath()
            wc = QColor(theme["water"])
            wc.setAlpha(160)
            p.setBrush(QBrush(wc))
            p.drawPath(wave_path)
        elif self.ptype == "lava":
            grad = QLinearGradient(sx, sy, sx, sy + sh)
            grad.setColorAt(0, QColor(theme["lava"]).lighter(150))
            grad.setColorAt(1, QColor(theme["lava"]).darker(150))
            p.setBrush(QBrush(grad))
            p.setPen(Qt.PenStyle.NoPen)
            p.drawRect(QRectF(sx, sy, sw, sh))
            if self.anim % 20 < 10:
                bc = QColor(255, 200, 0, 180)
                p.setBrush(QBrush(bc))
                for bi in range(0, int(sw), 30):
                    bw = random.randint(4, 12)
                    bh2 = random.randint(4, 16)
                    p.drawEllipse(QRectF(sx + bi + random.randint(-5, 5),
                                         sy - bh2/2, bw, bh2))


# ─────────────────────────────────────────────────────────────────────────────
class Player:
    W, H = 28, 44

    def __init__(self, x, y):
        self.x, self.y = float(x), float(y)
        self.vx, self.vy = 0.0, 0.0
        self.on_ground = False
        self.facing = 1
        self.state = "idle"
        self.anim_tick = 0
        self.hp = 100
        self.max_hp = 100
        self.mp = 100
        self.max_mp = 100
        self.xp = 0
        self.level = 1
        self.lives = 3
        self.ammo = 60
        self.grenades = 5
        self.score = 0
        self.kills = 0
        self.combo = 0
        self.combo_timer = 0
        self.shoot_cooldown = 0
        self.grenade_cooldown = 0
        self.special_cooldown = 0
        self.hurt_timer = 0
        self.invincible = 0
        self.running = False
        self.ducking = False
        self.alive = True
        self.jump_count = 0
        self.max_jumps = 2

    def get_rect(self):
        h = self.H // 2 if self.ducking else self.H
        return QRectF(self.x - self.W/2, self.y - h, self.W, h)

    def handle_input(self, keys, bullets, grenades, particles, floats, theme):
        self.running = keys.get(Qt.Key.Key_Shift, False)
        spd = RUN_SPEED if self.running else PLAYER_SPEED
        self.ducking = keys.get(Qt.Key.Key_S, False) and self.on_ground

        if not self.ducking:
            if keys.get(Qt.Key.Key_A, False):
                self.vx = -spd
                self.facing = -1
                self.state = "run" if self.running else "walk"
            elif keys.get(Qt.Key.Key_D, False):
                self.vx = spd
                self.facing = 1
                self.state = "run" if self.running else "walk"
            else:
                self.vx *= 0.7
                if self.on_ground:
                    self.state = "idle"
        else:
            self.vx *= 0.6
            self.state = "duck"

        if not self.on_ground:
            self.state = "jump"

        # Shoot
        if self.shoot_cooldown > 0:
            self.shoot_cooldown -= 1
        if keys.get(Qt.Key.Key_Space, False) and self.shoot_cooldown == 0 and self.ammo > 0:
            self._shoot(bullets, theme)
            self.shoot_cooldown = 8
            self.ammo -= 1

        # Grenade
        if self.grenade_cooldown > 0:
            self.grenade_cooldown -= 1
        if keys.get(Qt.Key.Key_Q, False) and self.grenade_cooldown == 0 and self.grenades > 0:
            self._throw_grenade(grenades)
            self.grenade_cooldown = 60
            self.grenades -= 1

        # Special
        if self.special_cooldown > 0:
            self.special_cooldown -= 1
        if keys.get(Qt.Key.Key_E, False) and self.special_cooldown == 0 and self.mp >= 30:
            self._special(bullets, particles, theme)
            self.special_cooldown = 120
            self.mp = max(0, self.mp - 30)

        # Combo timer
        if self.combo_timer > 0:
            self.combo_timer -= 1
        else:
            self.combo = 0

        # MP regen
        if self.mp < self.max_mp and random.random() < 0.01:
            self.mp = min(self.max_mp, self.mp + 1)
        # HP regen
        if self.hp < self.max_hp and random.random() < 0.002:
            self.hp = min(self.max_hp, self.hp + 1)

        if self.hurt_timer > 0:
            self.hurt_timer -= 1
        if self.invincible > 0:
            self.invincible -= 1

    def _shoot(self, bullets, theme):
        angle = 0.0
        bx = self.x + self.facing * (self.W/2 + 8)
        by = self.y - self.H * 0.6
        vx = BULLET_SPEED * self.facing
        vy = math.tan(angle) * vx
        bullets.append(Bullet(bx, by, vx, vy, True, theme["bullet_player"], 7))
        if self.level >= 3:
            bullets.append(Bullet(bx, by - 4, vx, vy - 0.5, True, theme["bullet_player"], 5))
            bullets.append(Bullet(bx, by + 4, vx, vy + 0.5, True, theme["bullet_player"], 5))

    def _throw_grenade(self, grenades):
        grenades.append(Grenade(
            self.x + self.facing * 10,
            self.y - self.H * 0.7,
            self.facing * GRENADE_VEL,
            -8.0
        ))

    def _special(self, bullets, particles, theme):
        for ang in range(-30, 31, 15):
            rad = math.radians(ang)
            vx = BULLET_SPEED * 1.2 * self.facing * math.cos(rad)
            vy = -BULLET_SPEED * 0.4 * math.sin(rad)
            b = Bullet(self.x + self.facing * 14, self.y - self.H * 0.6,
                       vx, vy, True, "#00ffff", 8)
            b.damage = 35
            b.pierce = True
            bullets.append(b)
        for _ in range(20):
            particles.append(Particle(
                self.x, self.y - self.H/2, "#00ffff",
                random.uniform(-5, 5), random.uniform(-6, -1), 6, 0.9
            ))

    def update(self, platforms, world_h):
        if not self.alive:
            return
        self.vy += GRAVITY
        self.x += self.vx
        self.y += self.vy
        self.anim_tick += 1

        self.on_ground = False
        for plat in platforms:
            pr = plat.rect
            if (self.x - self.W/2 < pr.right() and
                    self.x + self.W/2 > pr.left()):
                # Landing on top
                prev_y = self.y - self.vy
                if (prev_y <= pr.top() + 8 and self.y >= pr.top() and
                        self.vy >= 0):
                    self.y = pr.top()
                    self.vy = 0
                    self.on_ground = True
                    self.jump_count = 0
                # Ceiling
                elif (prev_y - self.H >= pr.bottom() - 8 and
                      self.y - self.H <= pr.bottom() and self.vy < 0):
                    self.y = pr.bottom() + self.H
                    self.vy = 0
                # Side collisions
                if (pr.top() < self.y <= pr.bottom()):
                    if self.x < pr.left() + pr.width()/2:
                        self.x = pr.left() - self.W/2
                    else:
                        self.x = pr.right() + self.W/2
                    self.vx = 0

        # Fall off world
        if self.y > world_h + 100:
            self.take_damage(999)

        # World bounds
        self.x = max(self.W/2, self.x)

    def jump(self):
        if self.jump_count < self.max_jumps:
            self.vy = JUMP_VEL
            self.jump_count += 1
            self.on_ground = False

    def take_damage(self, dmg):
        if self.invincible > 0:
            return
        self.hp -= dmg
        self.hurt_timer = 20
        self.invincible = 60
        if self.hp <= 0:
            self.hp = 0
            self.lives -= 1
            if self.lives <= 0:
                self.alive = False
            else:
                self.hp = self.max_hp
                self.invincible = 120

    def add_kill(self, pts, floats):
        self.kills += 1
        self.combo += 1
        self.combo_timer = 120
        self.score += pts * max(1, self.combo)
        self.xp += pts // 5
        if self.xp >= self.level * 100:
            self.xp -= self.level * 100
            self.level += 1
            self.max_hp = min(200, self.max_hp + 15)
            self.hp = self.max_hp
            self.max_mp = min(200, self.max_mp + 10)
            floats.append(FloatText(self.x - 30, self.y - 60, "LEVEL UP!", "#ffff00", 16))
        if floats is not None:
            color = "#ff8800" if self.combo < 3 else "#ff4400" if self.combo < 6 else "#ff0000"
            floats.append(FloatText(self.x + random.randint(-20,20),
                                     self.y - 50,
                                     f"+{pts * max(1,self.combo)}", color))
            if self.combo >= 3:
                floats.append(FloatText(self.x - 20, self.y - 70,
                                         f"x{self.combo} COMBO!", "#ff6600", 13))

    def draw(self, p, ox, oy, theme):
        if not self.alive:
            return
        sx = self.x - ox
        sy = self.y - oy
        t = self.anim_tick
        is_hurt = self.hurt_timer > 0 and (self.hurt_timer % 4 < 2)
        is_invincible = self.invincible > 0 and self.invincible % 6 < 3

        if is_invincible:
            p.setOpacity(0.5)

        p.save()
        p.translate(sx, sy)
        if self.facing == -1:
            p.scale(-1, 1)

        duck_scale = 0.6 if self.ducking else 1.0
        H = self.H

        # Legs animation
        leg_ang = math.sin(t * 0.3) * 20 if self.state in ("walk","run") else 0
        leg_spd = 1.5 if self.running else 1.0
        leg_ang *= leg_spd

        # Boots
        bc = QColor(theme["player_boot"])
        p.setBrush(QBrush(bc))
        p.setPen(Qt.PenStyle.NoPen)
        if not self.ducking:
            # Left boot
            p.save()
            p.translate(-6, 0)
            p.rotate(leg_ang)
            p.drawRoundedRect(QRectF(-5, -14, 10, 16), 3, 3)
            # Sole
            p.setBrush(QBrush(bc.darker(140)))
            p.drawRect(QRectF(-6, 2, 12, 4))
            p.restore()
            # Right boot
            p.save()
            p.translate(6, 0)
            p.rotate(-leg_ang)
            p.drawRoundedRect(QRectF(-5, -14, 10, 16), 3, 3)
            p.setBrush(QBrush(bc.darker(140)))
            p.drawRect(QRectF(-6, 2, 12, 4))
            p.restore()

        # Body armor
        ac = QColor(theme["player_armor"]) if not is_hurt else QColor("#ff4444")
        grad = QLinearGradient(-12, -H*0.8, 12, -H*0.2)
        grad.setColorAt(0, QColor(theme["player_body"]).lighter(120))
        grad.setColorAt(0.5, QColor(theme["player_body"]) if not is_hurt else QColor("#ff2222"))
        grad.setColorAt(1, ac)
        p.setBrush(QBrush(grad))
        p.setPen(Qt.PenStyle.NoPen)
        p.drawRoundedRect(QRectF(-11, -H * duck_scale * 0.75, 22,
                                  H * duck_scale * 0.45), 4, 4)

        # Armor details
        p.setBrush(QBrush(ac))
        p.drawRect(QRectF(-10, -H*duck_scale*0.68, 8, 5))
        p.drawRect(QRectF(2, -H*duck_scale*0.68, 8, 5))

        # Arms
        arm_ang = math.sin(t * 0.3) * 15 if self.state in ("walk","run") else \
                  -30 if self.state == "jump" else 0
        arm_color = QColor(theme["player_body"])
        p.setBrush(QBrush(arm_color))
        # Left arm
        p.save()
        p.translate(-11, -H * duck_scale * 0.6)
        p.rotate(-arm_ang - 10)
        p.drawRoundedRect(QRectF(-4, 0, 8, 16), 3, 3)
        p.restore()
        # Right arm (gun arm)
        p.save()
        p.translate(11, -H * duck_scale * 0.6)
        p.rotate(arm_ang - 10)
        p.drawRoundedRect(QRectF(-4, 0, 8, 16), 3, 3)

        # Gun
        gc = QColor(theme["player_gun"])
        p.setBrush(QBrush(gc))
        gun_y = 10
        p.drawRoundedRect(QRectF(-3, gun_y - 5, 22, 9), 3, 3)
        # Barrel
        p.setBrush(QBrush(gc.darker(130)))
        p.drawRect(QRectF(16, gun_y - 3, 14, 6))
        # Muzzle flash
        if self.shoot_cooldown > 5:
            fc = QColor(255, 220, 0, 200)
            p.setBrush(QBrush(fc))
            p.drawEllipse(QRectF(28, gun_y - 6, 12, 12))
        p.restore()

        # Helmet
        hc = QColor(theme["player_helmet"]) if not is_hurt else QColor("#ff6666")
        grad_h = QRadialGradient(0, -H*duck_scale*0.88, 14)
        grad_h.setColorAt(0, hc.lighter(130))
        grad_h.setColorAt(1, hc.darker(110))
        p.setBrush(QBrush(grad_h))
        p.setPen(Qt.PenStyle.NoPen)
        p.drawEllipse(QRectF(-12, -H*duck_scale - 2, 24, 22))

        # Visor
        vc = QColor(50, 180, 255, 180)
        p.setBrush(QBrush(vc))
        p.drawRoundedRect(QRectF(-8, -H*duck_scale + 4, 16, 8), 3, 3)
        # Visor reflection
        p.setBrush(QBrush(QColor(255,255,255,100)))
        p.drawRoundedRect(QRectF(-6, -H*duck_scale + 5, 6, 3), 1, 1)

        # Face
        sc2 = QColor(theme["player_skin"])
        p.setBrush(QBrush(sc2))
        p.drawRoundedRect(QRectF(-7, -H*duck_scale*0.92, 14, 10), 3, 3)

        p.restore()
        p.setOpacity(1.0)


# ─────────────────────────────────────────────────────────────────────────────
class Enemy:
    TYPES = {
        "soldier": {"hp": 50, "spd": 1.5, "pts": 100, "w": 26, "h": 40,
                    "shoot_cd": 90, "patrol": True, "fly": False},
        "heavy":   {"hp": 120,"spd": 0.9, "pts": 250, "w": 32, "h": 46,
                    "shoot_cd": 60, "patrol": True, "fly": False},
        "scout":   {"hp": 30, "spd": 3.0, "pts": 150, "w": 22, "h": 36,
                    "shoot_cd": 50, "patrol": True, "fly": False},
        "drone":   {"hp": 40, "spd": 2.2, "pts": 200, "w": 28, "h": 20,
                    "shoot_cd": 70, "patrol": True, "fly": True},
        "boss":    {"hp": 800,"spd": 1.2, "pts": 2000,"w": 54, "h": 70,
                    "shoot_cd": 30, "patrol": False, "fly": False},
    }

    def __init__(self, x, y, etype, color_idx=0):
        self.x, self.y = float(x), float(y)
        self.etype = etype
        cfg = self.TYPES[etype]
        self.hp = cfg["hp"]
        self.max_hp = cfg["hp"]
        self.spd = cfg["spd"]
        self.pts = cfg["pts"]
        self.W = cfg["w"]
        self.H = cfg["h"]
        self.shoot_cd = cfg["shoot_cd"]
        self.patrol = cfg["patrol"]
        self.fly = cfg["fly"]
        self.color_idx = color_idx
        self.vx, self.vy = (-self.spd), 0.0
        self.facing = -1
        self.on_ground = False
        self.alive = True
        self.anim_tick = 0
        self.shoot_timer = random.randint(0, self.shoot_cd)
        self.hurt_timer = 0
        self.patrol_x1 = x - 120
        self.patrol_x2 = x + 120
        self.state = "patrol"
        self.aggro = False
        self.fly_phase = random.uniform(0, math.pi * 2)

    def get_rect(self):
        return QRectF(self.x - self.W/2, self.y - self.H, self.W, self.H)

    def update(self, player, bullets, platforms, particles, world_w, world_h):
        if not self.alive:
            return
        self.anim_tick += 1
        if self.hurt_timer > 0:
            self.hurt_timer -= 1

        dx = player.x - self.x
        dist = abs(dx)
        self.aggro = dist < 320 and player.alive

        if self.fly:
            self._update_fly(player, bullets, particles)
        else:
            self._update_ground(player, bullets, platforms, world_h)

        # Patrol bounds
        if self.x < self.patrol_x1:
            self.vx = abs(self.vx)
            self.facing = 1
        if self.x > self.patrol_x2:
            self.vx = -abs(self.vx)
            self.facing = -1

        self.x = max(self.W/2, min(world_w - self.W/2, self.x))

    def _update_ground(self, player, bullets, platforms, world_h):
        if self.aggro:
            dx = player.x - self.x
            self.vx = self.spd * (1 if dx > 0 else -1) * (1.3 if self.etype == "boss" else 1)
            self.facing = 1 if dx > 0 else -1

        self.vy += GRAVITY
        self.x += self.vx
        self.y += self.vy

        self.on_ground = False
        for plat in platforms:
            pr = plat.rect
            if (self.x - self.W/2 < pr.right() and
                    self.x + self.W/2 > pr.left()):
                prev_y = self.y - self.vy
                if prev_y <= pr.top() + 10 and self.y >= pr.top() and self.vy >= 0:
                    self.y = pr.top()
                    self.vy = 0
                    self.on_ground = True

        if self.y > world_h + 100:
            self.alive = False

        # Shooting
        self.shoot_timer -= 1
        if self.shoot_timer <= 0 and self.aggro:
            self._shoot(player, bullets)
            self.shoot_timer = self.shoot_cd + random.randint(-10, 10)

    def _update_fly(self, player, bullets, particles):
        self.fly_phase += 0.03
        if self.aggro:
            dx = player.x - self.x
            dy = (player.y - 80) - self.y
            self.x += dx * 0.02 * self.spd
            self.y += dy * 0.02 * self.spd + math.sin(self.fly_phase) * 1.5
            self.facing = 1 if dx > 0 else -1
        else:
            self.x += self.vx
            self.y += math.sin(self.fly_phase) * 1.5

        self.shoot_timer -= 1
        if self.shoot_timer <= 0 and self.aggro:
            self._shoot(player, bullets)
            self.shoot_timer = self.shoot_cd

    def _shoot(self, player, bullets):
        dx = player.x - self.x
        dy = (player.y - player.H/2) - (self.y - self.H/2)
        dist = math.hypot(dx, dy)
        if dist < 0.1:
            return
        spd = ENEMY_BULLET_SPEED
        vx = dx / dist * spd
        vy = dy / dist * spd
        color = "#ff3300" if self.etype == "boss" else "#ff6644"
        b = Bullet(self.x + self.facing * self.W/2,
                   self.y - self.H * 0.6,
                   vx, vy, False, color, 6)
        if self.etype == "boss":
            b.damage = 20
        elif self.etype == "heavy":
            b.damage = 15
        else:
            b.damage = 10
        bullets.append(b)
        if self.etype == "boss":
            # Boss shoots spread
            for ang in [-15, 15]:
                rad = math.radians(ang)
                cos_a = math.cos(rad)
                sin_a = math.sin(rad)
                bvx = vx * cos_a - vy * sin_a
                bvy = vx * sin_a + vy * cos_a
                b2 = Bullet(self.x + self.facing * self.W/2,
                            self.y - self.H * 0.5,
                            bvx, bvy, False, "#ff6600", 5)
                b2.damage = 12
                bullets.append(b2)

    def take_damage(self, dmg, particles, theme):
        self.hp -= dmg
        self.hurt_timer = 10
        # Blood particles
        for _ in range(6):
            particles.append(Particle(
                self.x + random.uniform(-self.W/3, self.W/3),
                self.y - self.H * 0.5,
                theme["blood"], 0, -1, 4, 0.7, 0.15
            ))
        if self.hp <= 0:
            self.alive = False
            # Death explosion
            for _ in range(25):
                c = random.choice(theme["explosion"])
                particles.append(Particle(
                    self.x + random.uniform(-self.W/2, self.W/2),
                    self.y - self.H/2,
                    c, 0, 0, random.randint(4, 10), 1.0, 0.05, 0.03
                ))

    def draw(self, p, ox, oy, theme):
        if not self.alive:
            return
        sx = self.x - ox
        sy = self.y - oy
        t = self.anim_tick
        is_hurt = self.hurt_timer > 0 and (self.hurt_timer % 3 < 2)

        if self.etype == "drone":
            self._draw_drone(p, sx, sy, t, theme, is_hurt)
        elif self.etype == "boss":
            self._draw_boss(p, sx, sy, t, theme, is_hurt)
        else:
            self._draw_soldier(p, sx, sy, t, theme, is_hurt)

        # HP bar
        bar_w = self.W + 10
        bar_h = 5
        bx = sx - bar_w/2
        by = sy - self.H - 10
        p.setBrush(QBrush(QColor(theme["hp_bg"])))
        p.setPen(Qt.PenStyle.NoPen)
        p.drawRoundedRect(QRectF(bx, by, bar_w, bar_h), 2, 2)
        fill = bar_w * (self.hp / self.max_hp)
        hp_color = QColor("#44ff44") if self.hp > self.max_hp*0.5 else \
                   QColor("#ffaa00") if self.hp > self.max_hp*0.25 else QColor("#ff3300")
        p.setBrush(QBrush(hp_color))
        p.drawRoundedRect(QRectF(bx, by, fill, bar_h), 2, 2)

    def _draw_soldier(self, p, sx, sy, t, theme, is_hurt):
        p.save()
        p.translate(sx, sy)
        if self.facing == 1:
            p.scale(-1, 1)

        H = self.H
        W = self.W
        leg_ang = math.sin(t * 0.25) * 18 if self.vx != 0 else 0

        ci = self.color_idx % 3
        if ci == 0:
            body_c = QColor(theme["enemy1_body"])
            armor_c = QColor(theme["enemy1_armor"])
        elif ci == 1:
            body_c = QColor(theme["enemy2_body"])
            armor_c = QColor(theme["enemy2_armor"])
        else:
            body_c = QColor(theme["enemy3_body"])
            armor_c = QColor(theme["enemy3_armor"])

        if is_hurt:
            body_c = QColor("#ffaaaa")
            armor_c = QColor("#ff8888")

        # Boots
        p.setBrush(QBrush(QColor(theme["player_boot"]).darker(120)))
        p.setPen(Qt.PenStyle.NoPen)
        p.save(); p.translate(-6, 0); p.rotate(leg_ang)
        p.drawRoundedRect(QRectF(-4, -12, 8, 13), 2, 2); p.restore()
        p.save(); p.translate(6, 0); p.rotate(-leg_ang)
        p.drawRoundedRect(QRectF(-4, -12, 8, 13), 2, 2); p.restore()

        # Body
        grad = QLinearGradient(-W/2, -H*0.7, W/2, -H*0.2)
        grad.setColorAt(0, body_c.lighter(115))
        grad.setColorAt(1, armor_c)
        p.setBrush(QBrush(grad))
        p.drawRoundedRect(QRectF(-W/2 + 2, -H*0.7, W - 4, H*0.42), 3, 3)

        # Arms
        arm_ang = math.sin(t * 0.25) * 12 if self.vx != 0 else 0
        p.setBrush(QBrush(body_c))
        p.save(); p.translate(-W/2 + 1, -H*0.6); p.rotate(-arm_ang)
        p.drawRoundedRect(QRectF(-3, 0, 7, 14), 2, 2); p.restore()
        p.save(); p.translate(W/2 - 1, -H*0.6); p.rotate(arm_ang)
        p.drawRoundedRect(QRectF(-4, 0, 7, 14), 2, 2)
        # Gun
        p.setBrush(QBrush(QColor(theme["player_gun"]).darker(110)))
        p.drawRoundedRect(QRectF(-3, 6, 18, 7), 2, 2)
        p.drawRect(QRectF(14, 8, 10, 4))
        p.restore()

        # Head
        grad_h = QRadialGradient(0, -H*0.86, 11)
        grad_h.setColorAt(0, body_c.lighter(120))
        grad_h.setColorAt(1, armor_c)
        p.setBrush(QBrush(grad_h))
        p.drawEllipse(QRectF(-10, -H - 2, 20, 20))

        # Helmet stripe
        p.setBrush(QBrush(QColor("#aaaaaa")))
        p.drawRect(QRectF(-10, -H + 4, 20, 5))

        # Eyes (menacing)
        p.setBrush(QBrush(QColor("#ff2200")))
        p.drawEllipse(QRectF(-6, -H + 10, 5, 4))
        p.drawEllipse(QRectF(1, -H + 10, 5, 4))

        p.restore()

    def _draw_drone(self, p, sx, sy, t, theme, is_hurt):
        p.save()
        p.translate(sx, sy - self.H/2)

        hover = math.sin(t * 0.08) * 4
        p.translate(0, hover)

        ci = self.color_idx % 3
        if ci == 0:
            bc = QColor(theme["enemy1_body"])
            ac = QColor(theme["enemy1_armor"])
        elif ci == 1:
            bc = QColor(theme["enemy2_body"])
            ac = QColor(theme["enemy2_armor"])
        else:
            bc = QColor(theme["enemy3_body"])
            ac = QColor(theme["enemy3_armor"])

        if is_hurt:
            bc = QColor("#ffaaaa")
            ac = QColor("#ff8888")

        # Body
        grad = QRadialGradient(0, 0, 18)
        grad.setColorAt(0, bc.lighter(160))
        grad.setColorAt(1, bc.darker(140))
        p.setBrush(QBrush(grad))
        p.setPen(Qt.PenStyle.NoPen)
        p.drawEllipse(QRectF(-18, -12, 36, 24))

        # Armor stripe
        p.setBrush(QBrush(ac))
        p.drawRect(QRectF(-16, -6, 32, 6))

        # Central eye
        eye_glow = QRadialGradient(0, 0, 6)
        eye_glow.setColorAt(0, QColor("#ff8888"))
        eye_glow.setColorAt(1, QColor("#cc0000"))
        p.setBrush(QBrush(eye_glow))
        p.drawEllipse(QRectF(-6, -4, 12, 8))
        p.setBrush(QBrush(QColor("#ff0000")))
        p.drawEllipse(QRectF(-2, -2, 4, 4))

        # Rotors (4 rotors)
        rotor_ang = (t * 18) % 360
        for rx, ry in [(-22, -10), (22, -10), (-22, 10), (22, 10)]:
            p.save()
            p.translate(rx, ry)
            p.rotate(rotor_ang if (rx + ry) % 4 == 0 else -rotor_ang)
            rc = QColor(ac.lighter(150))
            rc.setAlpha(180)
            p.setBrush(QBrush(rc))
            p.setPen(QPen(ac.darker(120), 1))
            p.drawRoundedRect(QRectF(-10, -2, 20, 4), 2, 2)
            p.drawRoundedRect(QRectF(-2, -10, 4, 20), 2, 2)
            # Rotor hub
            p.setBrush(QBrush(ac.darker(120)))
            p.setPen(Qt.PenStyle.NoPen)
            p.drawEllipse(QRectF(-3, -3, 6, 6))
            p.restore()

        # Rotor arms
        p.setBrush(QBrush(ac.darker(110)))
        p.setPen(Qt.PenStyle.NoPen)
        p.drawRect(QRectF(-24, -3, 12, 6))
        p.drawRect(QRectF(12, -3, 12, 6))
        p.drawRect(QRectF(-4, -14, 8, 12))
        p.drawRect(QRectF(-4, 2, 8, 12))

        # Gun turret below
        p.setBrush(QBrush(bc.darker(150)))
        p.drawRoundedRect(QRectF(-4, 8, 8, 12), 2, 2)
        p.drawRect(QRectF(-2, 18, 4, 8))

        # Thruster glow
        if self.aggro:
            tc = QColor(0, 150, 255, 120)
            p.setBrush(QBrush(tc))
            p.drawEllipse(QRectF(-8, 10, 16, 8))

        p.restore()

    def _draw_boss(self, p, sx, sy, t, theme, is_hurt):
        p.save()
        p.translate(sx, sy)
        if self.facing == 1:
            p.scale(-1, 1)

        H = self.H
        W = self.W

        bc = QColor(theme["boss_body"])
        ac = QColor(theme["boss_armor"])
        if is_hurt:
            bc = QColor("#ffaaaa")
            ac = QColor("#ff8888")

        # Legs
        leg_ang = math.sin(t * 0.2) * 14
        p.setBrush(QBrush(QColor(theme["player_boot"]).darker(150)))
        p.setPen(Qt.PenStyle.NoPen)
        p.save()
        p.translate(-12, 0)
        p.rotate(leg_ang)
        p.drawRoundedRect(QRectF(-7, -22, 14, 24), 4, 4)
        p.setBrush(QBrush(QColor(theme["player_boot"]).darker(180)))
        p.drawRect(QRectF(-8, 2, 16, 5))
        p.restore()
        p.save()
        p.translate(12, 0)
        p.rotate(-leg_ang)
        p.drawRoundedRect(QRectF(-7, -22, 14, 24), 4, 4)
        p.setBrush(QBrush(QColor(theme["player_boot"]).darker(180)))
        p.drawRect(QRectF(-8, 2, 16, 5))
        p.restore()

        # Torso
        grad = QLinearGradient(-W/2, -H*0.72, W/2, -H*0.1)
        grad.setColorAt(0, bc.lighter(160))
        grad.setColorAt(0.4, bc)
        grad.setColorAt(1, ac.darker(130))
        p.setBrush(QBrush(grad))
        p.drawRoundedRect(QRectF(-W/2 + 3, -H*0.72, W - 6, H*0.52), 7, 7)

        # Chest armor plates
        p.setBrush(QBrush(ac))
        p.drawRoundedRect(QRectF(-W/2 + 6, -H*0.65, (W-12)//2 - 1, H*0.18), 3, 3)
        p.drawRoundedRect(QRectF(2, -H*0.65, (W-12)//2 - 1, H*0.18), 3, 3)

        # Chest glow core
        core_pulse = abs(math.sin(t * 0.05)) * 0.6 + 0.4
        cc = QColor(255, int(80 * core_pulse), 0, int(200 * core_pulse))
        p.setBrush(QBrush(cc))
        p.drawEllipse(QRectF(-8, -H*0.52, 16, 14))

        # Left arm (cannon arm)
        p.setBrush(QBrush(ac))
        p.save()
        p.translate(-W/2 + 3, -H*0.62)
        arm_ang = math.sin(t * 0.15) * 8 - 15
        p.rotate(-arm_ang)
        p.drawRoundedRect(QRectF(-6, 0, 12, 28), 4, 4)
        # Cannon barrel
        p.setBrush(QBrush(ac.darker(160)))
        p.drawRoundedRect(QRectF(-5, 24, 10, 22), 3, 3)
        p.drawRoundedRect(QRectF(-7, 40, 14, 8), 4, 4)
        # Muzzle flash
        if self.shoot_timer < 5:
            fc = QColor(255, 160, 0, 200)
            p.setBrush(QBrush(fc))
            p.drawEllipse(QRectF(-8, 46, 16, 14))
        p.restore()

        # Right arm (shield arm)
        p.setBrush(QBrush(ac))
        p.save()
        p.translate(W/2 - 3, -H*0.62)
        arm_ang2 = math.sin(t * 0.15) * 8 + 15
        p.rotate(arm_ang2)
        p.drawRoundedRect(QRectF(-6, 0, 12, 26), 4, 4)
        # Shield
        p.setBrush(QBrush(ac.lighter(130)))
        p.setPen(QPen(QColor("#ffaa00"), 2))
        p.drawRoundedRect(QRectF(-9, 22, 18, 28), 5, 5)
        p.setPen(Qt.PenStyle.NoPen)
        p.restore()

        # Shoulder pads
        p.setBrush(QBrush(ac.darker(110)))
        p.drawRoundedRect(QRectF(-W/2 - 2, -H*0.72, 16, 12), 4, 4)
        p.drawRoundedRect(QRectF(W/2 - 14, -H*0.72, 16, 12), 4, 4)

        # Head
        grad_h = QRadialGradient(0, -H*0.88, 22)
        grad_h.setColorAt(0, bc.lighter(170))
        grad_h.setColorAt(0.6, bc)
        grad_h.setColorAt(1, ac.darker(120))
        p.setBrush(QBrush(grad_h))
        p.setPen(Qt.PenStyle.NoPen)
        p.drawEllipse(QRectF(-18, -H - 4, 36, 36))

        # Helmet jaw plate
        p.setBrush(QBrush(ac.darker(130)))
        p.drawRoundedRect(QRectF(-16, -H + 14, 32, 10), 3, 3)

        # Eyes (glowing)
        eye_pulse = abs(math.sin(t * 0.07))
        for ex, ey in [(-9, -H + 4), (3, -H + 4)]:
            eg = QRadialGradient(ex + 4, ey + 4, 6)
            eg.setColorAt(0, QColor(255, int(100 * eye_pulse), 0, 255))
            eg.setColorAt(1, QColor(180, 0, 0, 200))
            p.setBrush(QBrush(eg))
            p.drawEllipse(QRectF(ex, ey, 10, 8))

        # Head crest
        p.setBrush(QBrush(QColor("#ffaa00")))
        crest = QPainterPath()
        crest.moveTo(-4, -H - 4)
        crest.lineTo(0, -H - 18)
        crest.lineTo(4, -H - 4)
        p.drawPath(crest)

        # HP bar (big, for boss)
        bar_w = W + 30
        bar_h = 8
        bx = -bar_w / 2
        by = -H - 28
        p.setBrush(QBrush(QColor(theme["hp_bg"])))
        p.drawRoundedRect(QRectF(bx, by, bar_w, bar_h), 3, 3)
        fill = bar_w * (self.hp / self.max_hp)
        hp_color = QColor("#44ff44") if self.hp > self.max_hp * 0.5 else \
                   QColor("#ffaa00") if self.hp > self.max_hp * 0.25 else QColor("#ff3300")
        p.setBrush(QBrush(hp_color))
        p.drawRoundedRect(QRectF(bx, by, fill, bar_h), 3, 3)
        p.setPen(QPen(QColor(theme["hp_border"]), 1))
        p.setBrush(Qt.BrushStyle.NoBrush)
        p.drawRoundedRect(QRectF(bx, by, bar_w, bar_h), 3, 3)
        p.setPen(Qt.PenStyle.NoPen)

        p.restore()


# ─────────────────────────────────────────────────────────────────────────────
class Level:
    def __init__(self, idx, world_w, world_h, theme):
        self.idx = idx
        self.world_w = world_w
        self.world_h = world_h
        self.platforms = []
        self.enemies = []
        self.decorations = []
        self._build(theme)

    def _build(self, theme):
        wh = self.world_h
        ww = self.world_w

        # Ground
        self.platforms.append(Platform(0, wh - 40, ww, 40, "solid", theme))

        configs = [
            # Level 1 - basic
            [
                (150, wh-160, 200, 20), (450, wh-220, 180, 20),
                (750, wh-160, 160, 20), (950, wh-260, 200, 20),
                (1200, wh-180, 180, 20),(1450, wh-300, 220, 20),
                (1700, wh-200, 160, 20),(1950, wh-260, 200, 20),
                (2200, wh-160, 180, 20),(2450, wh-300, 200, 20),
            ],
            # Level 2 - more complex
            [
                (100, wh-140, 160, 20), (320, wh-220, 140, 20),
                (520, wh-300, 160, 20), (720, wh-200, 120, 20),
                (900, wh-320, 180, 20), (1100, wh-180, 140, 20),
                (1300, wh-260, 160, 20),(1500, wh-340, 200, 20),
                (1760, wh-220, 140, 20),(1960, wh-300, 160, 20),
                (2200, wh-180, 180, 20),(2440, wh-280, 180, 20),
            ],
            # Level 3 - boss level
            [
                (200, wh-160, 180, 20), (500, wh-260, 160, 20),
                (800, wh-180, 140, 20), (1050, wh-300, 200, 20),
                (1300, wh-220, 160, 20),(1560, wh-340, 180, 20),
                (1800, wh-200, 200, 20),(2060, wh-280, 160, 20),
                (2300, wh-180, 200, 20),
            ],
        ]

        plat_cfg = configs[min(self.idx, len(configs)-1)]
        for x, y, w, h in plat_cfg:
            self.platforms.append(Platform(x, y, w, h, "solid", theme))

        # Water / lava hazards
        if self.idx >= 1:
            self.platforms.append(Platform(600, wh-40, 200, 40, "water", theme))
        if self.idx >= 2:
            self.platforms.append(Platform(1400, wh-40, 200, 40, "lava", theme))

        # Enemies
        enemy_cfgs = [
            [("soldier",400,wh-80,0), ("soldier",700,wh-80,1),
             ("scout",1000,wh-80,2),  ("soldier",1300,wh-80,0),
             ("heavy",1600,wh-80,1),  ("scout",1900,wh-80,2),
             ("soldier",2200,wh-80,0),("heavy",2450,wh-80,1)],
            [("soldier",300,wh-80,1), ("drone",600,wh-200,0),
             ("heavy",900,wh-80,2),   ("scout",1100,wh-80,1),
             ("drone",1400,wh-200,2), ("heavy",1700,wh-80,0),
             ("soldier",2000,wh-80,1),("drone",2300,wh-200,2),
             ("heavy",2500,wh-80,0)],
            [("soldier",400,wh-80,0), ("heavy",700,wh-80,1),
             ("drone",1000,wh-200,2), ("scout",1200,wh-80,0),
             ("heavy",1500,wh-80,2),  ("drone",1800,wh-200,1),
             ("boss",2300,wh-80,0)],
        ]
        ecfg = enemy_cfgs[min(self.idx, len(enemy_cfgs)-1)]
        for etype, ex, ey, ci in ecfg:
            e = Enemy(ex, ey, etype, ci)
            e.patrol_x1 = ex - 150
            e.patrol_x2 = ex + 150
            self.enemies.append(e)


# ─────────────────────────────────────────────────────────────────────────────
class GameCanvas(QWidget):
    WORLD_W = 2800
    WORLD_H = 600

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)

        self.theme_name = "dark"
        self.lang = "en"
        self.theme = THEMES[self.theme_name]
        self.tr = TR[self.lang]

        self.game_state = "idle"   # idle / playing / paused / gameover / victory
        self.fps = 0
        self._fps_counter = 0
        self._fps_timer = 0
        self.keys = {}

        self._init_game()

        self.timer = QTimer(self)
        self.timer.timeout.connect(self._tick)
        self.timer.start(16)

    def _init_game(self):
        self.player = Player(80, self.WORLD_H - 80)
        self.level_idx = 0
        self.level = Level(self.level_idx, self.WORLD_W, self.WORLD_H, self.theme)
        self.bullets = []
        self.grenades = []
        self.particles = []
        self.floats = []
        self.camera_x = 0.0
        self.camera_y = 0.0
        self.wave = 1
        self.bg_stars = [(random.randint(0, self.WORLD_W),
                          random.randint(0, self.WORLD_H // 2),
                          random.uniform(0.5, 2.5)) for _ in range(120)]
        self.bg_clouds = [(random.randint(0, self.WORLD_W),
                           random.randint(20, 180),
                           random.uniform(60, 160),
                           random.uniform(30, 70),
                           random.uniform(0.2, 0.6)) for _ in range(14)]
        self.bg_mountains = [(random.randint(0, self.WORLD_W),
                              random.randint(80, 260),
                              random.randint(80, 200)) for _ in range(18)]

    def set_theme(self, name):
        self.theme_name = name
        self.theme = THEMES[name]
        self.level = Level(self.level_idx, self.WORLD_W, self.WORLD_H, self.theme)

    def set_lang(self, lang):
        self.lang = lang
        self.tr = TR[lang]

    def start_game(self):
        self._init_game()
        self.game_state = "playing"
        self.setFocus()

    def toggle_pause(self):
        if self.game_state == "playing":
            self.game_state = "paused"
        elif self.game_state == "paused":
            self.game_state = "playing"
            self.setFocus()

    def restart_game(self):
        self._init_game()
        self.game_state = "playing"
        self.setFocus()

    def _tick(self):
        self._fps_counter += 1
        self._fps_timer += 16
        if self._fps_timer >= 1000:
            self.fps = self._fps_counter
            self._fps_counter = 0
            self._fps_timer = 0

        if self.game_state == "playing":
            self._update()
        self.update()

    def _update(self):
        pl = self.player
        platforms = self.level.platforms

        pl.handle_input(self.keys, self.bullets, self.grenades,
                        self.particles, self.floats, self.theme)
        pl.update(platforms, self.WORLD_H)

        # Bullets
        for b in self.bullets:
            b.update(platforms, self.WORLD_W, self.WORLD_H)
        self.bullets = [b for b in self.bullets if b.alive]

        # Grenades
        for g in self.grenades:
            g.update(platforms, self.WORLD_H)
        exploded = [g for g in self.grenades if not g.alive]
        self.grenades = [g for g in self.grenades if g.alive]
        for g in exploded:
            self._explode(g.x, g.y, 80, 50, self.theme["explosion"])

        # Enemies
        for e in self.level.enemies:
            e.update(pl, self.bullets, platforms, self.particles, self.WORLD_W, self.WORLD_H)

        # Bullet-enemy collisions
        for b in self.bullets:
            if not b.alive or not b.is_player:
                continue
            for e in self.level.enemies:
                if not e.alive:
                    continue
                er = e.get_rect()
                if er.contains(QPointF(b.x, b.y)):
                    e.take_damage(b.damage, self.particles, self.theme)
                    if not b.pierce:
                        b.alive = False
                    if not e.alive:
                        pl.add_kill(e.pts, self.floats)
                        self._explode(e.x, e.y - e.H/2, 40, 20, self.theme["explosion"])
                    break

        # Bullet-player collisions
        for b in self.bullets:
            if not b.alive or b.is_player:
                continue
            pr = pl.get_rect()
            if pr.contains(QPointF(b.x, b.y)):
                b.alive = False
                pl.take_damage(b.damage)
                for _ in range(8):
                    self.particles.append(Particle(
                        pl.x, pl.y - pl.H/2, self.theme["blood"],
                        0, -1, 4, 0.7, 0.1
                    ))

        # Enemy-player contact damage
        for e in self.level.enemies:
            if not e.alive:
                continue
            er = e.get_rect()
            pr = pl.get_rect()
            if er.intersects(pr) and pl.invincible == 0:
                pl.take_damage(5 if e.etype != "boss" else 15)

        # Particles & floats
        for part in self.particles:
            part.update()
        self.particles = [pt for pt in self.particles if pt.life > 0]
        for ft in self.floats:
            ft.update()
        self.floats = [ft for ft in self.floats if ft.life > 0]

        # Camera
        target_cx = pl.x - self.width() * 0.35
        target_cy = (pl.y - self.height() * 0.6)
        self.camera_x += (target_cx - self.camera_x) * 0.1
        self.camera_y += (target_cy - self.camera_y) * 0.08
        self.camera_x = max(0, min(self.WORLD_W - self.width(), self.camera_x))
        self.camera_y = max(0, min(self.WORLD_H - self.height(), self.camera_y))

        # Level complete check
        all_dead = all(not e.alive for e in self.level.enemies)
        if all_dead and len(self.level.enemies) > 0:
            self.level_idx += 1
            if self.level_idx >= 3:
                self.game_state = "victory"
            else:
                self.level = Level(self.level_idx, self.WORLD_W, self.WORLD_H, self.theme)
                self.player.x = 80
                self.player.y = self.WORLD_H - 80
                self.bullets.clear()
                self.grenades.clear()
                self.floats.append(FloatText(
                    self.player.x, self.player.y - 80,
                    self.tr["level_up"], "#ffff00", 20))

        # Game over check
        if not pl.alive:
            self.game_state = "gameover"

    def _explode(self, x, y, count, radius, colors):
        for _ in range(count):
            ang = random.uniform(0, math.pi * 2)
            spd = random.uniform(1, radius * 0.08)
            vx = math.cos(ang) * spd
            vy = math.sin(ang) * spd - random.uniform(1, 4)
            c = random.choice(colors)
            sz = random.randint(3, 10)
            self.particles.append(Particle(x, y, c, vx, vy, sz, 1.0, 0.04, 0.025))

    def keyPressEvent(self, event):
        self.keys[event.key()] = True
        if event.key() == Qt.Key.Key_W:
            if self.game_state == "playing":
                self.player.jump()
        if event.key() == Qt.Key.Key_Escape:
            self.toggle_pause()

    def keyReleaseEvent(self, event):
        self.keys[event.key()] = False

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        W, H = self.width(), self.height()
        ox, oy = self.camera_x, self.camera_y

        # Background
        self._draw_bg(p, W, H, ox, oy)

        # World objects
        self._draw_decorations(p, ox, oy, W, H)
        for plat in self.level.platforms:
            plat.draw(p, ox, oy, self.theme)
        for part in self.particles:
            part.draw(p)
        for b in self.bullets:
            b.draw(p, ox, oy)
        for g in self.grenades:
            g.draw(p, ox, oy)
        for e in self.level.enemies:
            e.draw(p, ox, oy, self.theme)
        self.player.draw(p, ox, oy, self.theme)
        for ft in self.floats:
            ft.draw(p)

        # HUD
        self._draw_hud(p, W, H)

        # Overlays
        if self.game_state == "idle":
            self._draw_overlay(p, W, H, self.tr["press_start"], "#58a6ff")
        elif self.game_state == "paused":
            self._draw_overlay(p, W, H, self.tr["paused"], "#ffcc00")
        elif self.game_state == "gameover":
            self._draw_overlay(p, W, H, self.tr["game_over"], "#ff4444")
        elif self.game_state == "victory":
            self._draw_overlay(p, W, H, self.tr["victory"], "#44ff88")

        p.end()

    def _draw_bg(self, p, W, H, ox, oy):
        grad = QLinearGradient(0, 0, 0, H)
        grad.setColorAt(0, QColor(self.theme["sky_top"]))
        grad.setColorAt(1, QColor(self.theme["sky_bot"]))
        p.setBrush(QBrush(grad))
        p.setPen(Qt.PenStyle.NoPen)
        p.drawRect(QRect(0, 0, W, H))

        # Stars (parallax 0.15)
        p.setBrush(QBrush(QColor(self.theme["star"])))
        for sx, sy, sz in self.bg_stars:
            screen_x = (sx - ox * 0.15) % self.WORLD_W
            screen_y = sy - oy * 0.05
            if -4 < screen_x < W + 4 and -4 < screen_y < H + 4:
                c = QColor(self.theme["star"])
                c.setAlpha(180)
                p.setBrush(QBrush(c))
                p.drawEllipse(QRectF(screen_x - sz/2, screen_y - sz/2, sz, sz))

        # Mountains (parallax 0.35)
        for mx, my, mw in self.bg_mountains:
            screen_x = (mx - ox * 0.35) % (self.WORLD_W * 0.35 + W)
            screen_y = H - (self.WORLD_H - my - oy) * (H / self.WORLD_H)
            mc = QColor(self.theme["mountain"])
            p.setBrush(QBrush(mc))
            p.setPen(Qt.PenStyle.NoPen)
            mpath = QPainterPath()
            mpath.moveTo(screen_x - mw/2, H)
            mpath.lineTo(screen_x, screen_y)
            mpath.lineTo(screen_x + mw/2, H)
            p.drawPath(mpath)

        # Clouds (parallax 0.55)
        for cx, cy, cw, ch, _ in self.bg_clouds:
            screen_x = (cx - ox * 0.55) % (self.WORLD_W + W)
            screen_y = cy - oy * 0.1
            if -cw < screen_x < W + cw:
                cc = QColor(self.theme["cloud"])
                cc.setAlpha(180)
                p.setBrush(QBrush(cc))
                p.setPen(Qt.PenStyle.NoPen)
                p.drawEllipse(QRectF(screen_x - cw/2, screen_y, cw, ch))
                p.drawEllipse(QRectF(screen_x - cw/3, screen_y - ch*0.3, cw*0.7, ch))
                p.drawEllipse(QRectF(screen_x, screen_y, cw*0.6, ch*0.8))

    def _draw_decorations(self, p, ox, oy, W, H):
        # Trees
        for i in range(0, self.WORLD_W, 180):
            tx = i - ox
            if -60 < tx < W + 60:
                ty = self.WORLD_H - 40 - oy
                if -80 < ty < H + 20:
                    p.setBrush(QBrush(QColor(self.theme["tree_trunk"])))
                    p.setPen(Qt.PenStyle.NoPen)
                    p.drawRect(QRectF(tx - 5, ty - 55, 10, 55))
                    p.setBrush(QBrush(QColor(self.theme["tree_leaf"])))
                    p.drawEllipse(QRectF(tx - 22, ty - 90, 44, 45))
                    p.drawEllipse(QRectF(tx - 16, ty - 108, 32, 35))
                    p.drawEllipse(QRectF(tx - 10, ty - 122, 20, 25))

        # Crates
        for i in range(300, self.WORLD_W, 400):
            cx = i - ox
            if -40 < cx < W + 40:
                cy = self.WORLD_H - 40 - 30 - oy
                if -40 < cy < H + 40:
                    p.setBrush(QBrush(QColor(self.theme["crate"])))
                    p.setPen(QPen(QColor(self.theme["crate_dark"]), 2))
                    p.drawRect(QRectF(cx - 15, cy, 30, 30))
                    p.setPen(QPen(QColor(self.theme["crate_dark"]), 1))
                    p.drawLine(QPointF(cx - 15, cy + 15), QPointF(cx + 15, cy + 15))
                    p.drawLine(QPointF(cx, cy), QPointF(cx, cy + 30))

    def _draw_hud(self, p, W, H):
        pl = self.player
        th = self.theme
        tr = self.tr

        # HUD background bar
        hud_h = 64
        hc = QColor(th["hud_bg"])
        p.setBrush(QBrush(hc))
        p.setPen(Qt.PenStyle.NoPen)
        p.drawRect(QRect(0, 0, W, hud_h))

        bar_x = 10
        bar_y = 8
        bar_w = max(100, W // 5)
        bar_h = 12

        def draw_bar(bx, by, val, mx, fill, bg, border, label):
            p.setBrush(QBrush(QColor(bg)))
            p.setPen(Qt.PenStyle.NoPen)
            p.drawRoundedRect(QRectF(bx, by, bar_w, bar_h), 3, 3)
            ratio = max(0, min(1, val / max(1, mx)))
            p.setBrush(QBrush(QColor(fill)))
            p.drawRoundedRect(QRectF(bx, by, bar_w * ratio, bar_h), 3, 3)
            p.setPen(QPen(QColor(border), 1))
            p.setBrush(Qt.BrushStyle.NoBrush)
            p.drawRoundedRect(QRectF(bx, by, bar_w, bar_h), 3, 3)
            p.setPen(QPen(QColor(th["text_primary"]), 1))
            p.setFont(QFont("Arial", 8, QFont.Weight.Bold))
            p.drawText(QPointF(bx + 3, by + bar_h - 2), f"{label}: {val}/{mx}")

        draw_bar(bar_x, bar_y,
                 pl.hp, pl.max_hp,
                 th["hp_fill"], th["hp_bg"], th["hp_border"], tr["hp"])
        draw_bar(bar_x, bar_y + 16,
                 pl.mp, pl.max_mp,
                 th["mp_fill"], th["mp_bg"], th["mp_border"], tr["mp"])
        draw_bar(bar_x, bar_y + 32,
                 pl.xp, pl.level * 100,
                 th["xp_fill"], th["xp_bg"], th["xp_border"], tr["xp"])

        # Score / Level / Lives / Ammo
        f12 = QFont("Arial", 11, QFont.Weight.Bold)
        f10 = QFont("Arial", 9)
        mid_x = bar_x + bar_w + 20

        p.setFont(f12)
        p.setPen(QPen(QColor(th["text_score"]), 1))
        p.drawText(QPointF(mid_x, 20), f"{tr['score']}: {pl.score:,}")

        p.setPen(QPen(QColor(th["text_accent"]), 1))
        p.drawText(QPointF(mid_x, 36), f"{tr['level']}: {pl.level}  {tr['wave']}: {self.level_idx+1}")

        p.setPen(QPen(QColor(th["text_primary"]), 1))
        p.drawText(QPointF(mid_x, 52), f"{tr['lives']}: {'♥ ' * max(0,pl.lives)}  {tr['ammo']}: {pl.ammo}")

        # Combo display
        if pl.combo >= 2 and pl.combo_timer > 0:
            combo_alpha = min(255, int(pl.combo_timer * 3))
            cc = QColor("#ff6600")
            cc.setAlpha(combo_alpha)
            p.setPen(QPen(cc, 1))
            p.setFont(QFont("Arial", 16, QFont.Weight.Bold))
            p.drawText(QPointF(W/2 - 40, 50), f"x{pl.combo} {tr['combo']}!")

        # Controls hint
        p.setFont(QFont("Arial", 8))
        p.setPen(QPen(QColor(th["text_secondary"]), 1))
        p.drawText(QPointF(W - 340, 20), tr["controls"])
        p.drawText(QPointF(W - 340, 34), tr["controls2"])

        # FPS
        p.setFont(f10)
        p.setPen(QPen(QColor(th["text_secondary"]), 1))
        p.drawText(QPointF(W - 60, 52), f"{tr['fps']}: {self.fps}")

        # Kill counter
        p.setFont(f10)
        p.setPen(QPen(QColor(th["text_secondary"]), 1))
        remaining = sum(1 for e in self.level.enemies if e.alive)
        p.drawText(QPointF(W - 200, 52),
                   f"{tr['kills']}: {pl.kills}  {tr['enemies']}: {remaining}")

    def _draw_overlay(self, p, W, H, text, color):
        oc = QColor(self.theme["overlay"])
        p.setBrush(QBrush(oc))
        p.setPen(Qt.PenStyle.NoPen)
        p.drawRect(QRect(0, 0, W, H))

        # Panel
        pw, ph = min(500, W - 40), 180
        px, py = (W - pw) // 2, (H - ph) // 2
        pc = QColor(self.theme["panel_bg"])
        pc.setAlpha(230)
        p.setBrush(QBrush(pc))
        p.setPen(QPen(QColor(color), 2))
        p.drawRoundedRect(QRectF(px, py, pw, ph), 14, 14)

        p.setFont(QFont("Arial", 32, QFont.Weight.Bold))
        p.setPen(QPen(QColor(color), 1))
        fm = p.fontMetrics()
        tw = fm.horizontalAdvance(text)
        p.drawText(QPointF(W/2 - tw/2, py + 70), text)

        if self.game_state in ("gameover", "victory"):
            p.setFont(QFont("Arial", 14))
            p.setPen(QPen(QColor(self.theme["text_secondary"]), 1))
            sub = f"{self.tr['score']}: {self.player.score:,}  |  {self.tr['kills']}: {self.player.kills}"
            tw2 = p.fontMetrics().horizontalAdvance(sub)
            p.drawText(QPointF(W/2 - tw2/2, py + 110), sub)

        if self.game_state == "idle":
            p.setFont(QFont("Arial", 13))
            p.setPen(QPen(QColor(self.theme["text_secondary"]), 1))
            ct = self.tr["controls"]
            ct2 = self.tr["controls2"]
            tw3 = p.fontMetrics().horizontalAdvance(ct)
            p.drawText(QPointF(W/2 - tw3/2, py + 110), ct)
            tw4 = p.fontMetrics().horizontalAdvance(ct2)
            p.drawText(QPointF(W/2 - tw4/2, py + 135), ct2)


# ─────────────────────────────────────────────────────────────────────────────
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Metal Blaze")
        self.resize(1100, 680)
        self.setMinimumSize(720, 480)

        self.theme_name = "dark"
        self.lang = "en"

        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QHBoxLayout(central)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Game canvas
        self.canvas = GameCanvas()
        main_layout.addWidget(self.canvas, 1)

        # Side panel
        self.panel = QFrame()
        self.panel.setFixedWidth(180)
        self.panel.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Expanding)
        panel_layout = QVBoxLayout(self.panel)
        panel_layout.setContentsMargins(10, 14, 10, 14)
        panel_layout.setSpacing(10)

        # Title
        self.lbl_title = QLabel(TR[self.lang]["title"])
        self.lbl_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_title.setFont(QFont("Arial", 14, QFont.Weight.Bold))
        panel_layout.addWidget(self.lbl_title)

        sep0 = QFrame(); sep0.setFrameShape(QFrame.Shape.HLine)
        panel_layout.addWidget(sep0)

        # Buttons
        self.btn_start = QPushButton(TR[self.lang]["start"])
        self.btn_pause = QPushButton(TR[self.lang]["pause"])
        self.btn_restart = QPushButton(TR[self.lang]["restart"])

        for btn in (self.btn_start, self.btn_pause, self.btn_restart):
            btn.setMinimumHeight(36)
            btn.setFont(QFont("Arial", 10, QFont.Weight.Bold))
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            panel_layout.addWidget(btn)

        sep1 = QFrame(); sep1.setFrameShape(QFrame.Shape.HLine)
        panel_layout.addWidget(sep1)

        # Theme
        self.lbl_theme = QLabel(TR[self.lang]["theme"])
        self.lbl_theme.setFont(QFont("Arial", 9))
        panel_layout.addWidget(self.lbl_theme)
        self.combo_theme = QComboBox()
        self.combo_theme.addItems([TR[self.lang]["dark"], TR[self.lang]["light"]])
        self.combo_theme.setFont(QFont("Arial", 9))
        panel_layout.addWidget(self.combo_theme)

        sep2 = QFrame(); sep2.setFrameShape(QFrame.Shape.HLine)
        panel_layout.addWidget(sep2)

        # Language
        self.lbl_lang = QLabel(TR[self.lang]["language"])
        self.lbl_lang.setFont(QFont("Arial", 9))
        panel_layout.addWidget(self.lbl_lang)
        self.combo_lang = QComboBox()
        self.combo_lang.addItems(["English", "中文", "فارسی"])
        self.combo_lang.setFont(QFont("Arial", 9))
        panel_layout.addWidget(self.combo_lang)

        sep3 = QFrame(); sep3.setFrameShape(QFrame.Shape.HLine)
        panel_layout.addWidget(sep3)

        # Stats labels
        self.lbl_score = QLabel()
        self.lbl_level = QLabel()
        self.lbl_lives = QLabel()
        self.lbl_fps = QLabel()
        for lbl in (self.lbl_score, self.lbl_level, self.lbl_lives, self.lbl_fps):
            lbl.setFont(QFont("Arial", 9))
            lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
            panel_layout.addWidget(lbl)

        panel_layout.addStretch(1)
        main_layout.addWidget(self.panel)

        # Connections
        self.btn_start.clicked.connect(self.canvas.start_game)
        self.btn_pause.clicked.connect(self._toggle_pause)
        self.btn_restart.clicked.connect(self.canvas.restart_game)
        self.combo_theme.currentIndexChanged.connect(self._change_theme)
        self.combo_lang.currentIndexChanged.connect(self._change_lang)

        # Stats update timer
        self.stats_timer = QTimer(self)
        self.stats_timer.timeout.connect(self._update_stats)
        self.stats_timer.start(200)

        self._apply_theme()

    def _toggle_pause(self):
        self.canvas.toggle_pause()
        tr = TR[self.lang]
        if self.canvas.game_state == "paused":
            self.btn_pause.setText(tr["resume"])
        else:
            self.btn_pause.setText(tr["pause"])

    def _change_theme(self, idx):
        self.theme_name = "dark" if idx == 0 else "light"
        self.canvas.set_theme(self.theme_name)
        self._apply_theme()

    def _change_lang(self, idx):
        langs = ["en", "zh", "fa"]
        self.lang = langs[idx]
        self.canvas.set_lang(self.lang)
        self._update_texts()

    def _update_texts(self):
        tr = TR[self.lang]
        self.lbl_title.setText(tr["title"])
        self.btn_start.setText(tr["start"])
        self.btn_pause.setText(tr["pause"] if self.canvas.game_state != "paused" else tr["resume"])
        self.btn_restart.setText(tr["restart"])
        self.lbl_theme.setText(tr["theme"])
        self.lbl_lang.setText(tr["language"])
        self.combo_theme.setItemText(0, tr["dark"])
        self.combo_theme.setItemText(1, tr["light"])
        self.setWindowTitle(tr["title"])

    def _update_stats(self):
        pl = self.canvas.player
        tr = TR[self.lang]
        th = THEMES[self.theme_name]
        self.lbl_score.setText(f"{tr['score']}: {pl.score:,}")
        self.lbl_level.setText(f"{tr['level']}: {pl.level}")
        self.lbl_lives.setText(f"{tr['lives']}: {'♥ ' * max(0, pl.lives)}")
        self.lbl_fps.setText(f"{tr['fps']}: {self.canvas.fps}")
        score_c = th["text_score"]
        self.lbl_score.setStyleSheet(f"color: {score_c};")
        self.lbl_level.setStyleSheet(f"color: {th['text_accent']};")
        self.lbl_lives.setStyleSheet(f"color: {th['hp_fill']};")
        self.lbl_fps.setStyleSheet(f"color: {th['text_secondary']};")

    def _apply_theme(self):
        th = THEMES[self.theme_name]
        self.setStyleSheet(f"background-color: {th['bg']}; color: {th['text_primary']};")
        self.panel.setStyleSheet(f"""
            QFrame {{
                background-color: {th['panel_bg']};
                border-left: 1px solid {th['panel_border']};
            }}
            QLabel {{
                color: {th['text_primary']};
                background: transparent;
                border: none;
            }}
            QFrame[frameShape="4"] {{
                color: {th['separator']};
                border: none;
                border-top: 1px solid {th['separator']};
            }}
        """)
        self.lbl_title.setStyleSheet(f"color: {th['text_score']}; font-size: 14pt; font-weight: bold; border: none;")
        self.btn_start.setStyleSheet(f"""
            QPushButton {{
                background-color: {th['btn_start']}; color: {th['btn_text']};
                border: none; border-radius: 6px; padding: 6px;
            }}
            QPushButton:hover {{ background-color: {th['btn_start_h']}; }}
        """)
        self.btn_pause.setStyleSheet(f"""
            QPushButton {{
                background-color: {th['btn_pause']}; color: {th['btn_text']};
                border: none; border-radius: 6px; padding: 6px;
            }}
            QPushButton:hover {{ background-color: {th['btn_pause_h']}; }}
        """)
        self.btn_restart.setStyleSheet(f"""
            QPushButton {{
                background-color: {th['btn_restart']}; color: {th['btn_text']};
                border: none; border-radius: 6px; padding: 6px;
            }}
            QPushButton:hover {{ background-color: {th['btn_restart_h']}; }}
        """)
        self.combo_theme.setStyleSheet(f"""
            QComboBox {{
                background-color: {th['combo_bg']}; color: {th['combo_text']};
                border: 1px solid {th['panel_border']}; border-radius: 4px; padding: 3px;
            }}
            QComboBox::drop-down {{ border: none; }}
            QComboBox QAbstractItemView {{
                background-color: {th['combo_bg']}; color: {th['combo_text']};
                selection-background-color: {th['btn_start']};
            }}
        """)
        self.combo_lang.setStyleSheet(self.combo_theme.styleSheet())


# ─────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    win = MainWindow()
    win.show()
    sys.exit(app.exec())

