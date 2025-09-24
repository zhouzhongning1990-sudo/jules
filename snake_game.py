import pygame
import time
import random

pygame.init()

# Colors
white = (255, 255, 255)
yellow = (255, 255, 102)
black = (0, 0, 0)
red = (213, 50, 80)
green = (0, 255, 0)
blue = (50, 153, 213)

# Screen dimensions
dis_width = 800
dis_height = 600

# Global display object
dis = pygame.display.set_mode((dis_width, dis_height))
pygame.display.set_caption('Snake Game by Jules')

clock = pygame.time.Clock()
snake_block = 10

font_style = pygame.font.SysFont("bahnschrift", 25)
score_font = pygame.font.SysFont("comicsansms", 35)

class Snake:
    def __init__(self, speed):
        self.speed = speed
        self.list = []
        self.length = 1
        self.x1 = dis_width / 2
        self.y1 = dis_height / 2
        self.x1_change = 0
        self.y1_change = 0

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT and self.x1_change == 0:
                self.x1_change = -snake_block
                self.y1_change = 0
            elif event.key == pygame.K_RIGHT and self.x1_change == 0:
                self.x1_change = snake_block
                self.y1_change = 0
            elif event.key == pygame.K_UP and self.y1_change == 0:
                self.y1_change = -snake_block
                self.x1_change = 0
            elif event.key == pygame.K_DOWN and self.y1_change == 0:
                self.y1_change = snake_block
                self.x1_change = 0

    def move(self):
        self.x1 += self.x1_change
        self.y1 += self.y1_change

        head = [self.x1, self.y1]
        self.list.append(head)
        if len(self.list) > self.length:
            del self.list[0]

    def grow(self):
        self.length += 1

    def draw(self):
        for x in self.list:
            pygame.draw.rect(dis, black, [x[0], x[1], snake_block, snake_block])

    def has_collided(self):
        # Check wall collision
        if self.x1 >= dis_width or self.x1 < 0 or self.y1 >= dis_height or self.y1 < 0:
            return True
        # Check self collision
        head = [self.x1, self.y1]
        for x in self.list[:-1]:
            if x == head:
                return True
        return False

    def eats(self, food):
        return self.x1 == food.x and self.y1 == food.y

class Food:
    def __init__(self):
        self.x = 0
        self.y = 0
        self.spawn()

    def spawn(self):
        self.x = round(random.randrange(0, dis_width - snake_block) / 10.0) * 10.0
        self.y = round(random.randrange(0, dis_height - snake_block) / 10.0) * 10.0

    def draw(self):
        pygame.draw.rect(dis, green, [self.x, self.y, snake_block, snake_block])


def Your_score(score):
    value = score_font.render("Your Score: " + str(score), True, yellow)
    dis.blit(value, [0, 0])


def message(msg, color, y_displace=0):
    mesg = font_style.render(msg, True, color)
    text_rect = mesg.get_rect(center=(dis_width / 2, dis_height / 2 + y_displace))
    dis.blit(mesg, text_rect)


def gameLoop():
    game_over = False
    game_close = False

    snake = Snake(speed=15)
    food = Food()

    while not game_over:

        while game_close:
            dis.fill(blue)
            message("You Lost!", red, y_displace=-20)
            message("Press C-Play Again or Q-Quit", red, y_displace=20)
            Your_score(snake.length - 1)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    game_over = True
                    game_close = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        gameLoop() # Restart the game

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            snake.handle_event(event)

        snake.move()

        if snake.has_collided():
            game_close = True

        if snake.eats(food):
            food.spawn()
            snake.grow()

        # Drawing
        dis.fill(blue)
        food.draw()
        snake.draw()
        Your_score(snake.length - 1)
        pygame.display.update()

        clock.tick(snake.speed)

    pygame.quit()
    quit()

if __name__ == "__main__":
    gameLoop()
