import pygame
import random
import math
import sys

# 初始化 Pygame
pygame.init()

# 屏幕设置
WIDTH, HEIGHT = 800, 900
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Merry Christmas - 18 Years of Love")
clock = pygame.time.Clock()

# 颜色配置
BLACK = (5, 10, 25)  # 深蓝夜空
WHITE = (255, 255, 255)
GOLD = (255, 215, 100)
PINK = (255, 182, 193)
LIGHT_GREEN = (144, 238, 144)
BROWN = (101, 67, 33)

# 字体加载 (尝试加载系统字体，否则使用默认)
def get_font(size):
    try:
        return pygame.font.SysFont("Microsoft YaHei", size, bold=True)
    except:
        return pygame.font.Font(None, size)

TITLE_FONT = get_font(50)
SUBTITLE_FONT = get_font(28)

class Particle:
    """圣诞树粒子类"""
    def __init__(self, x, y, color, size, angle_speed, radius_offset, is_trunk=False):
        self.base_x = x
        self.base_y = y
        self.x = x
        self.y = y
        self.color = list(color)
        self.size = size
        self.angle = random.uniform(0, math.pi * 2)
        self.angle_speed = angle_speed
        self.radius_offset = radius_offset
        self.alpha = random.randint(100, 255)
        self.blink_speed = random.uniform(0.02, 0.05)
        self.is_trunk = is_trunk

    def update(self):
        # 旋转逻辑
        self.angle += self.angle_speed
        # 树干的旋转半径很小，几乎固定
        offset_x = math.cos(self.angle) * self.radius_offset
        # 营造3D透视感
        perspective_factor = 0.3 if not self.is_trunk else 0.8
        offset_z = math.sin(self.angle) * (self.radius_offset * perspective_factor)
        self.x = self.base_x + offset_x
        # 闪烁效果
        self.alpha = 127 + 128 * math.sin(pygame.time.get_ticks() * self.blink_speed)

    def draw(self, surface):
        s = pygame.Surface((self.size * 2, self.size * 2), pygame.SRCALPHA)
        color_with_alpha = (*self.color, int(self.alpha))
        pygame.draw.circle(s, color_with_alpha, (self.size, self.size), self.size)
        surface.blit(s, (self.x - self.size, self.y - self.size))

class Snowflake:
    """背景雪花类"""
    def __init__(self):
        self.x = random.randint(0, WIDTH)
        self.y = random.randint(-HEIGHT, 0)
        self.speed = random.uniform(1, 3)
        self.size = random.randint(2, 4)
        self.drift = random.uniform(-0.5, 0.5)

    def update(self):
        self.y += self.speed
        self.x += self.drift
        if self.y > HEIGHT:
            self.y = -10
            self.x = random.randint(0, WIDTH)

    def draw(self, surface):
        pygame.draw.circle(surface, (200, 220, 255, 150), (int(self.x), int(self.y)), self.size)

def draw_star(surface, x, y, size, pulse):
    """绘制发光的五角星"""
    scaled_size = size * (1 + 0.15 * math.sin(pulse))
    points = []
    for i in range(10):
        angle = math.radians(i * 36 - 90)
        # 交替使用内外半径形成星星
        r = scaled_size if i % 2 == 0 else scaled_size * 0.4
        px = x + r * math.cos(angle)
        py = y + r * math.sin(angle)
        points.append((px, py))
    
    # 绘制外发光
    for i in range(4, 0, -1):
        alpha = 60 // i
        pygame.draw.polygon(surface, (*GOLD[:3], alpha), points, i * 3)
    
    pygame.draw.polygon(surface, GOLD, points)

def create_tree_particles():
    """生成圣诞树和树干粒子群"""
    particles = []
    
    # 1. 圣诞树冠粒子 (1500个)
    tree_colors = [WHITE, PINK, GOLD, LIGHT_GREEN]
    num_tree = 1500
    for i in range(num_tree):
        h_ratio = i / num_tree
        y = 200 + h_ratio * 500
        max_radius = h_ratio * 250
        radius_offset = random.uniform(0, max_radius)
        color = random.choice(tree_colors)
        size = random.randint(1, 3)
        angle_speed = random.uniform(0.01, 0.03)
        particles.append(Particle(WIDTH//2, y, color, size, angle_speed, radius_offset))

    # 2. 树干粒子 (300个)
    num_trunk = 300
    for i in range(num_trunk):
        h_ratio = i / num_trunk
        y = 700 + h_ratio * 60  # 位于树底下方
        radius_offset = random.uniform(0, 25) # 树干宽度
        color = BROWN
        size = random.randint(1, 2)
        angle_speed = random.uniform(0.005, 0.015)
        particles.append(Particle(WIDTH//2, y, color, size, angle_speed, radius_offset, is_trunk=True))
        
    return particles

def main():
    tree_particles = create_tree_particles()
    snowflakes = [Snowflake() for _ in range(100)]
    pulse = 0
    
    # 底部光环表面
    glow_surf = pygame.Surface((600, 100), pygame.SRCALPHA)
    pygame.draw.ellipse(glow_surf, (100, 150, 255, 30), (0, 0, 600, 100))

    run = True
    while run:
        screen.fill(BLACK)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

        # 1. 绘制雪花
        for snow in snowflakes:
            snow.update()
            snow.draw(screen)

        # 2. 绘制底部光环
        screen.blit(glow_surf, (WIDTH//2 - 300, 730))

        # 3. 更新并绘制所有粒子 (树冠 + 树干)
        for p in tree_particles:
            p.update()
            p.draw(screen)

        # 4. 绘制树顶星星
        pulse += 0.05
        draw_star(screen, WIDTH//2, 185, 28, pulse)

        # 5. 绘制文字
        title_text = "Merry Christmas"
        subtitle_text = "Thank you for the past 18 years!"
        
        title_surf = TITLE_FONT.render(title_text, True, GOLD)
        sub_surf = SUBTITLE_FONT.render(subtitle_text, True, WHITE)
        
        screen.blit(title_surf, (WIDTH//2 - title_surf.get_width()//2, 790))
        screen.blit(sub_surf, (WIDTH//2 - sub_surf.get_width()//2, 840))

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()