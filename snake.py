import pygame
import random
import sys

# ================= SOZLAMALAR =================
pygame.init()

# Ranglar
BLACK   = (0, 0, 0)
WHITE   = (255, 255, 255)
RED     = (220, 20, 60)
GREEN   = (50, 205, 50)
DARK_GREEN = (0, 100, 0)
BLUE    = (0, 100, 255)

# O'lchamlar
BLOCK_SIZE = 20
WIDTH = 30   # 30 blok × 20 piksel = 600 px
HEIGHT = 20  # 20 blok × 20 piksel = 400 px
SCREEN_WIDTH = WIDTH * BLOCK_SIZE
SCREEN_HEIGHT = HEIGHT * BLOCK_SIZE

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("🐍 Snake Game  —  oddiy versiya")

clock = pygame.time.Clock()
font = pygame.font.SysFont("consolas", 32)
small_font = pygame.font.SysFont("consolas", 22)

# ================= SNAKE SINFI =================
class Snake:
    def __init__(self):
        self.reset()

    def reset(self):
        self.x = WIDTH // 2
        self.y = HEIGHT // 2
        self.direction = "RIGHT"
        self.body = [(self.x, self.y)]
        self.grow_pending = False

    def change_direction(self, new_dir):
        opposites = {"LEFT":"RIGHT", "RIGHT":"LEFT", "UP":"DOWN", "DOWN":"UP"}
        if new_dir != opposites.get(self.direction):
            self.direction = new_dir

    def move(self):
        if self.direction == "RIGHT":  dx, dy = 1, 0
        elif self.direction == "LEFT": dx, dy = -1, 0
        elif self.direction == "UP":   dx, dy = 0, -1
        elif self.direction == "DOWN": dx, dy = 0, 1

        self.x += dx
        self.y += dy

        # devorlardan o'tib ketish (wrap around)
        self.x %= WIDTH
        self.y %= HEIGHT

        self.body.insert(0, (self.x, self.y))

        if not self.grow_pending:
            self.body.pop()
        else:
            self.grow_pending = False

    def grow(self):
        self.grow_pending = True

    def check_collision_self(self):
        return (self.x, self.y) in self.body[1:]

    def draw(self):
        for i, (bx, by) in enumerate(self.body):
            color = DARK_GREEN if i == 0 else GREEN
            pygame.draw.rect(screen, color,
                             (bx*BLOCK_SIZE, by*BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE))
            # chiroyliroq qilish uchun ichki ramka
            pygame.draw.rect(screen, (0,80,0),
                             (bx*BLOCK_SIZE+2, by*BLOCK_SIZE+2, BLOCK_SIZE-4, BLOCK_SIZE-4), 1)


# ================= ASOSIY O‘YIN TSIKLI =================
def main():
    snake = Snake()
    food = (random.randint(0, WIDTH-1), random.randint(0, HEIGHT-1))
    score = 0

    running = True
    game_over = False

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if not game_over:
                    if event.key == pygame.K_UP or event.key == pygame.K_w:
                        snake.change_direction("UP")
                    elif event.key == pygame.K_DOWN or event.key == pygame.K_s:
                        snake.change_direction("DOWN")
                    elif event.key == pygame.K_LEFT or event.key == pygame.K_a:
                        snake.change_direction("LEFT")
                    elif event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                        snake.change_direction("RIGHT")
                    elif event.key == pygame.K_SPACE and game_over:
                        # qayta o‘ynash
                        snake.reset()
                        food = (random.randint(0,WIDTH-1), random.randint(0,HEIGHT-1))
                        score = 0
                        game_over = False

        if not game_over:
            snake.move()

            # ovqat yedingmi?
            if (snake.x, snake.y) == food:
                snake.grow()
                score += 1
                food = (random.randint(0, WIDTH-1), random.randint(0, HEIGHT-1))
                # ovqat ilon ustida tushib qolmasligi uchun
                while food in snake.body:
                    food = (random.randint(0, WIDTH-1), random.randint(0, HEIGHT-1))

            # o‘ziga urildimi?
            if snake.check_collision_self():
                game_over = True

        # CHIZISH
        screen.fill(BLACK)

        # ovqat (qizil doira)
        fx, fy = food
        pygame.draw.circle(screen,
                           RED,
                           (fx*BLOCK_SIZE + BLOCK_SIZE//2, fy*BLOCK_SIZE + BLOCK_SIZE//2),
                           BLOCK_SIZE//2 - 2)

        snake.draw()

        # Hisob
        score_text = font.render(f"{score}", True, WHITE)
        screen.blit(score_text, (SCREEN_WIDTH//2 - score_text.get_width()//2, 10))

        if game_over:
            go_text = font.render("GAME OVER", True, RED)
            restart_text = small_font.render("R → qayta o‘ynash   yoki   SPACE", True, (180,180,180))
            screen.blit(go_text, (SCREEN_WIDTH//2 - go_text.get_width()//2, SCREEN_HEIGHT//2 - 40))
            screen.blit(restart_text, (SCREEN_WIDTH//2 - restart_text.get_width()//2, SCREEN_HEIGHT//2 + 10))

        pygame.display.flip()
        clock.tick(12)   # tezlik (12 daqiqa ≈ o‘rtacha qulay)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()