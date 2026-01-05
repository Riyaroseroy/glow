import pygame
import math
import random

# --- INITIALIZE ---
pygame.init()
pygame.mixer.init(frequency=44100, size=-16, channels=1)
WIDTH, HEIGHT = 1000, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("The Nativity - Christmas Star Experience")
clock = pygame.time.Clock()

# --- COLORS ---
GOLD = (212, 175, 55)
NIGHT_BLUE = (5, 5, 25)
DESERT_SAND = (80, 60, 40)
MOUNTAIN_DARK = (25, 15, 40)
STAR_WHITE = (255, 255, 240)

# --- AUDIO ENGINE ---
def play_chime(freq):
    duration = 0.8
    sample_rate = 44100
    n_samples = int(duration * sample_rate)
    buf = bytearray()
    for i in range(n_samples):
        t = i / sample_rate
        val = int(127 * math.sin(2 * math.pi * freq * t) * math.exp(-3.5 * t))
        buf.append(val + 128)
    try:
        sound = pygame.mixer.Sound(buffer=buf)
        sound.set_volume(0.1)
        sound.play()
    except: pass

MELODY = [392, 440, 392, 329, 392, 440, 392, 329]
note_idx = 0
last_note_time = 0

class TreeParticle:
    def __init__(self):
        self.reset()
    def reset(self):
        self.y = 650
        self.angle = random.uniform(0, math.pi * 2)
        self.speed = random.uniform(1, 3)
        self.color = random.choice([(20, 160, 60), (200, 30, 30), (255, 215, 0)])
    def update(self):
        self.y -= self.speed
        dist = (self.y - 180) * 0.4
        self.x = WIDTH//2 + math.cos(self.angle + self.y * 0.04) * dist
        if self.y < 180: self.reset()

particles = [TreeParticle() for _ in range(500)]

def draw_star(surface, x, y, size):
    """Draws a traditional 8-pointed star of Bethlehem"""
    points = []
    pulse = (math.sin(pygame.time.get_ticks() * 0.004) + 1) * 5
    for i in range(16):
        angle = i * (math.pi / 8)
        # Alternate long and short rays
        r = (size + pulse) if i % 2 == 0 else (size * 0.4)
        if i == 4: r *= 2.5  # Long downward ray
        px = x + math.cos(angle - math.pi/2) * r
        py = y + math.sin(angle - math.pi/2) * r
        points.append((px, py))
    pygame.draw.polygon(surface, STAR_WHITE, points)
    # Inner glow
    pygame.draw.circle(surface, (255, 255, 255), (x, y), size // 3)

def draw_family(surface):
    # Joseph Silhouette (Left)
    j_x, j_y = 440, 650
    pygame.draw.ellipse(surface, (10, 10, 10), (j_x, j_y-70, 25, 75)) # Body
    pygame.draw.circle(surface, (10, 10, 10), (j_x+12, j_y-75), 12)  # Head
    pygame.draw.line(surface, (15, 15, 15), (j_x, j_y-10), (j_x-10, j_y-80), 3) # Staff
    
    # Mary Silhouette (Right - Kneeling)
    m_x, m_y = 530, 650
    pygame.draw.ellipse(surface, (15, 15, 15), (m_x, m_y-45, 30, 50)) # Body
    pygame.draw.circle(surface, (15, 15, 15), (m_x+15, m_y-50), 10)  # Head
    
    # Manger
    pygame.draw.polygon(surface, (40, 30, 20), [(485, 650), (515, 650), (525, 620), (475, 620)])
    # Baby Jesus Light
    pulse = (math.sin(pygame.time.get_ticks() * 0.008) + 1) / 2
    pygame.draw.circle(surface, (255, 250, 150), (500, 630), 8 + pulse * 4)

# --- MAIN LOOP ---
running = True
mountain_scroll = 0

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT: running = False

    screen.fill(NIGHT_BLUE)
    mountain_scroll += 0.4

    # 1. Parallax Mountains
    for i in range(-1, 3):
        mx = (i * 600) - (mountain_scroll % 600)
        pygame.draw.polygon(screen, MOUNTAIN_DARK, [(mx, 650), (mx+300, 300), (mx+600, 650)])

    # 2. Desert and People
    pygame.draw.rect(screen, DESERT_SAND, (0, 650, WIDTH, 150))
    for i in range(10):
        px = 100 + i * 90
        pygame.draw.ellipse(screen, (5, 5, 5), (px, 660, 18, 40))
        pygame.draw.circle(screen, (5, 5, 5), (px+9, 655), 7)

    # 3. Family and Star
    draw_family(screen)
    draw_star(screen, WIDTH//2, 180, 25)

    # 4. Tree Particles
    for p in particles:
        p.update()
        pygame.draw.circle(screen, p.color, (int(p.x), int(p.y)), 2)

    # 5. Golden Frame
    pygame.draw.rect(screen, GOLD, (20, 20, WIDTH-40, HEIGHT-40), 12)

    # Music Logic
    now = pygame.time.get_ticks()
    if now - last_note_time > 800:
        play_chime(MELODY[note_idx])
        note_idx = (note_idx + 1) % len(MELODY)
        last_note_time = now

    pygame.display.flip()
    clock.tick(60)

pygame.quit()