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
BLACK = (3, 5, 15)  # 更深邃的夜空
WHITE = (240, 245, 255)
GOLD = (255, 215, 100)
PINK = (255, 150, 200)
LIGHT_GREEN = (100, 255, 150)
DEEP_GREEN = (20, 80, 40)
BROWN = (70, 45, 25)

def get_font(size):
    try:
        return pygame.font.SysFont("Microsoft YaHei", size, bold=True)
    except:
        return pygame.font.Font(None, size)

TITLE_FONT = get_font(54)
SUBTITLE_FONT = get_font(26)

class Particle:
    """更高级的粒子类，支持发光和分层逻辑"""
    def __init__(self, x, y, color, size, angle_speed, radius_offset, layer_factor=1.0, is_light=False):
        self.base_x = x
        self.base_y = y
        self.x = x
        self.y = y
        self.color = color
        self.size = size
        self.angle = random.uniform(0, math.pi * 2)
        self.angle_speed = angle_speed
        self.radius_offset = radius_offset
        self.layer_factor = layer_factor
        self.is_light = is_light
        self.blink_offset = random.uniform(0, math.pi * 2)

    def update(self):
        # 旋转与微风摇曳
        t = pygame.time.get_ticks() * 0.001
        self.angle += self.angle_speed
        
        # 增加一点随风摆动的位移
        sway = math.sin(t + self.base_y * 0.01) * 5
        
        # 3D 投影计算
        cos_a = math.cos(self.angle)
        sin_a = math.sin(self.angle)
        
        # 限制旋转宽度以保持层次感
        self.x = self.base_x + cos_a * self.radius_offset + sway
        
        # 闪烁逻辑
        blink = math.sin(t * 3 + self.blink_offset)
        self.alpha = 150 + 105 * blink if self.is_light else 200

    def draw(self, surface):
        # 绘制带光晕的粒子
        pos = (int(self.x), int(self.y))
        
        if self.is_light:
            # 绘制外发光
            glow_size = self.size * 4
            glow_surf = pygame.Surface((glow_size * 2, glow_size * 2), pygame.SRCALPHA)
            pygame.draw.circle(glow_surf, (*self.color, 50), (glow_size, glow_size), glow_size)
            surface.blit(glow_surf, (pos[0] - glow_size, pos[1] - glow_size), special_flags=pygame.BLEND_RGB_ADD)
        
        pygame.draw.circle(surface, self.color, pos, self.size)

class Snowflake:
    def __init__(self):
        self.reset()
        self.y = random.randint(0, HEIGHT)

    def reset(self):
        self.x = random.randint(0, WIDTH)
        self.y = -10
        self.speed = random.uniform(0.5, 2.0)
        self.size = random.randint(1, 3)
        self.drift = random.uniform(-0.3, 0.3)

    def update(self):
        self.y += self.speed
        self.x += self.drift + math.sin(pygame.time.get_ticks() * 0.001) * 0.2
        if self.y > HEIGHT:
            self.reset()

    def draw(self, surface):
        pygame.draw.circle(surface, (255, 255, 255, 180), (int(self.x), int(self.y)), self.size)

def draw_star(surface, x, y, size):
    """绘制带射线光芒的星级树顶"""
    t = pygame.time.get_ticks() * 0.002
    pulse = 1 + 0.1 * math.sin(t)
    current_size = size * pulse
    
    # 绘制背景光晕
    for i in range(5, 0, -1):
        s = pygame.Surface((current_size*4, current_size*4), pygame.SRCALPHA)
        pygame.draw.circle(s, (*GOLD, 40//i), (current_size*2, current_size*2), i * current_size * 0.6)
        surface.blit(s, (x - current_size*2, y - current_size*2), special_flags=pygame.BLEND_RGB_ADD)

    # 绘制星体
    points = []
    for i in range(10):
        angle = math.radians(i * 36 - 90)
        r = current_size if i % 2 == 0 else current_size * 0.45
        points.append((x + r * math.cos(angle), y + r * math.sin(angle)))
    pygame.draw.polygon(surface, GOLD, points)
    pygame.draw.polygon(surface, WHITE, points, 2)

def create_advanced_tree():
    particles = []
    
    # 1. 树干 (更加扎实)
    for i in range(400):
        h = random.uniform(0, 80)
        y = 700 + h
        radius = random.uniform(0, 20)
        particles.append(Particle(WIDTH//2, y, BROWN, random.randint(1, 2), random.uniform(0.01, 0.02), radius))

    # 2. 分层树冠 (模拟真实树的层次感)
    layers = 6
    particles_per_layer = 300
    for l in range(layers):
        layer_top = 200 + (l * 80)
        layer_bottom = layer_top + 150
        
        for i in range(particles_per_layer):
            rel_h = random.random()
            y = layer_top + rel_h * (layer_bottom - layer_top)
            
            # 每一层都是一个锥形，底部比顶部宽
            # 整体树的形状：层数越多，半径越大
            layer_width_factor = (l + 1) * 45
            max_radius = rel_h * layer_width_factor
            
            radius = random.uniform(0, max_radius)
            color = random.choice([DEEP_GREEN, LIGHT_GREEN, WHITE, PINK])
            size = random.randint(1, 2)
            
            # 装饰灯珠 (约 20% 的粒子是发光的)
            is_light = random.random() > 0.8
            if is_light:
                color = random.choice([GOLD, PINK, WHITE])
                size = 3
            
            particles.append(Particle(WIDTH//2, y, color, size, random.uniform(0.01, 0.03), radius, is_light=is_light))

    # 3. 螺旋灯带 (额外增加的视觉引导线)
    for i in range(500):
        h_ratio = i / 500
        y = 200 + h_ratio * 500
        angle = h_ratio * math.pi * 12 # 绕树转6圈
        radius = h_ratio * 250
        
        p = Particle(WIDTH//2, y, GOLD, 3, 0, radius, is_light=True)
        p.angle = angle # 固定初始角度
        p.angle_speed = 0.02 # 整体旋转
        particles.append(p)

    return particles

def main():
    tree_particles = create_advanced_tree()
    snowflakes = [Snowflake() for _ in range(120)]
    
    # 地面反光
    ground_glow = pygame.Surface((WIDTH, 200), pygame.SRCALPHA)
    for i in range(100):
        alpha = 100 - i
        pygame.draw.ellipse(ground_glow, (50, 80, 150, alpha//2), (WIDTH//2 - 300, 0, 600, 150 - i))

    run = True
    while run:
        screen.fill(BLACK)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

        # 绘制雪花
        for snow in snowflakes:
            snow.update()
            snow.draw(screen)

        # 绘制地面反光
        screen.blit(ground_glow, (0, 720))

        # 排序粒子（简单的深度排序，y轴大的后画，即下面的盖住上面的）
        # 为了性能，我们不每帧全排，只分大类画
        for p in tree_particles:
            p.update()
            p.draw(screen)

        # 树顶星
        draw_star(screen, WIDTH//2, 190, 32)

        # 文字 UI (带阴影效果)
        title_text = "Merry Christmas"
        subtitle_text = "Thank you for the past 18 years!"
        
        t_surf = TITLE_FONT.render(title_text, True, GOLD)
        s_surf = SUBTITLE_FONT.render(subtitle_text, True, WHITE)
        
        # 简单的文字发光
        screen.blit(t_surf, (WIDTH//2 - t_surf.get_width()//2 + 2, 802)) # 阴影
        screen.blit(t_surf, (WIDTH//2 - t_surf.get_width()//2, 800))
        screen.blit(s_surf, (WIDTH//2 - s_surf.get_width()//2, 855))

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()