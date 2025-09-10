import pygame
import random
import sys

# 初始化pygame
pygame.init()

# 设置窗口大小和标题
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("贪吃蛇游戏")

# 设置颜色
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
DARK_GREEN = (0, 200, 0)
LIGHT_GREEN = (50, 255, 50)
BLUE = (0, 0, 255)

# 设置游戏参数
SNAKE_SIZE = 20
INITIAL_SPEED = 15
MIN_SPEED = 5
MAX_SPEED = 30

# 设置字体
font = pygame.font.SysFont("simhei", 40)
small_font = pygame.font.SysFont("simhei", 30)

# 时钟控制游戏速度
clock = pygame.time.Clock()

# 绘制蛇
def draw_snake(snake_size, snake_list, direction):
    # 绘制蛇身
    for i, segment in enumerate(snake_list):
        # 蛇头特殊处理
        if i == len(snake_list) - 1:
            # 蛇头使用深绿色
            pygame.draw.rect(window, DARK_GREEN, [segment[0], segment[1], snake_size, snake_size])
            
            # 根据方向绘制眼睛
            eye_size = snake_size // 5
            if direction == "right":
                # 右眼
                pygame.draw.circle(window, WHITE, 
                                   (segment[0] + snake_size - eye_size, segment[1] + eye_size), eye_size)
                # 左眼
                pygame.draw.circle(window, WHITE, 
                                   (segment[0] + snake_size - eye_size, segment[1] + snake_size - eye_size), eye_size)
            elif direction == "left":
                # 右眼
                pygame.draw.circle(window, WHITE, 
                                   (segment[0] + eye_size, segment[1] + eye_size), eye_size)
                # 左眼
                pygame.draw.circle(window, WHITE, 
                                   (segment[0] + eye_size, segment[1] + snake_size - eye_size), eye_size)
            elif direction == "up":
                # 右眼
                pygame.draw.circle(window, WHITE, 
                                   (segment[0] + eye_size, segment[1] + eye_size), eye_size)
                # 左眼
                pygame.draw.circle(window, WHITE, 
                                   (segment[0] + snake_size - eye_size, segment[1] + eye_size), eye_size)
            elif direction == "down":
                # 右眼
                pygame.draw.circle(window, WHITE, 
                                   (segment[0] + eye_size, segment[1] + snake_size - eye_size), eye_size)
                # 左眼
                pygame.draw.circle(window, WHITE, 
                                   (segment[0] + snake_size - eye_size, segment[1] + snake_size - eye_size), eye_size)
        else:
            # 蛇身使用渐变色
            if i % 2 == 0:
                pygame.draw.rect(window, GREEN, [segment[0], segment[1], snake_size, snake_size])
            else:
                pygame.draw.rect(window, LIGHT_GREEN, [segment[0], segment[1], snake_size, snake_size])

# 显示分数和速度
def show_score_and_speed(score, speed):
    score_text = font.render(f"分数: {score}", True, WHITE)
    window.blit(score_text, [10, 10])
    speed_text = small_font.render(f"速度: {speed}", True, WHITE)
    window.blit(speed_text, [10, 60])

# 显示游戏结束信息
def game_over(score):
    # 填充黑色背景
    window.fill(BLACK)
    
    # 显示游戏结束文字
    game_over_text = font.render("游戏结束！", True, RED)
    window.blit(game_over_text, [WINDOW_WIDTH // 2 - 120, WINDOW_HEIGHT // 2 - 60])
    
    # 显示最终分数
    score_text = font.render(f"最终分数: {score}", True, WHITE)
    window.blit(score_text, [WINDOW_WIDTH // 2 - 120, WINDOW_HEIGHT // 2])
    
    # 显示重新开始提示
    restart_text = small_font.render("按任意键重新开始", True, WHITE)
    window.blit(restart_text, [WINDOW_WIDTH // 2 - 120, WINDOW_HEIGHT // 2 + 60])
    
    pygame.display.update()
    
    # 等待用户按键重新开始
    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                waiting = False

# 游戏主循环
def game_loop():
    # 游戏结束标志
    game_over_flag = False
    
    # 初始化蛇的位置、长度和速度
    x = WINDOW_WIDTH // 2
    y = WINDOW_HEIGHT // 2
    x_change = 0
    y_change = 0
    snake_list = []
    length_of_snake = 1
    direction = "right"  # 初始方向
    snake_speed = INITIAL_SPEED  # 使用局部变量存储当前速度
    
    # 随机生成食物位置
    food_x = round(random.randrange(0, WINDOW_WIDTH - SNAKE_SIZE) / 20) * 20
    food_y = round(random.randrange(0, WINDOW_HEIGHT - SNAKE_SIZE) / 20) * 20
    
    # 游戏主循环
    while not game_over_flag:
        # 事件处理
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over_flag = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and x_change == 0:
                    x_change = -SNAKE_SIZE
                    y_change = 0
                    direction = "left"
                elif event.key == pygame.K_RIGHT and x_change == 0:
                    x_change = SNAKE_SIZE
                    y_change = 0
                    direction = "right"
                elif event.key == pygame.K_UP and y_change == 0:
                    y_change = -SNAKE_SIZE
                    x_change = 0
                    direction = "up"
                elif event.key == pygame.K_DOWN and y_change == 0:
                    y_change = SNAKE_SIZE
                    x_change = 0
                    direction = "down"
                # 加速减速功能
                elif event.key == pygame.K_w or event.key == pygame.K_PLUS or event.key == pygame.K_EQUALS:
                    if snake_speed < MAX_SPEED:
                        snake_speed += 2
                elif event.key == pygame.K_s or event.key == pygame.K_MINUS:
                    if snake_speed > MIN_SPEED:
                        snake_speed -= 2
        
        # 边界穿越功能 - 从一边出去从另一边进来
        if x >= WINDOW_WIDTH:
            x = 0
        elif x < 0:
            x = WINDOW_WIDTH - SNAKE_SIZE
        if y >= WINDOW_HEIGHT:
            y = 0
        elif y < 0:
            y = WINDOW_HEIGHT - SNAKE_SIZE
        
        # 更新蛇的位置
        x += x_change
        y += y_change
        
        # 填充背景
        window.fill(BLACK)
        
        # 绘制食物
        pygame.draw.rect(window, RED, [food_x, food_y, SNAKE_SIZE, SNAKE_SIZE])
        
        # 更新蛇的身体
        snake_head = []
        snake_head.append(x)
        snake_head.append(y)
        snake_list.append(snake_head)
        
        # 保持蛇的长度
        if len(snake_list) > length_of_snake:
            del snake_list[0]
        
        # 检测蛇是否咬到自己
        for segment in snake_list[:-1]:
            if segment == snake_head:
                game_over(length_of_snake - 1)
                game_loop()
        
        # 绘制蛇
        draw_snake(SNAKE_SIZE, snake_list, direction)
        
        # 显示分数和速度
        show_score_and_speed(length_of_snake - 1, snake_speed)
        
        # 检测蛇是否吃到食物
        if x == food_x and y == food_y:
            # 重新生成食物位置
            food_x = round(random.randrange(0, WINDOW_WIDTH - SNAKE_SIZE) / 20) * 20
            food_y = round(random.randrange(0, WINDOW_HEIGHT - SNAKE_SIZE) / 20) * 20
            # 增加蛇的长度
            length_of_snake += 1
        
        # 更新显示
        pygame.display.update()
        
        # 控制游戏速度
        clock.tick(snake_speed)
    
    pygame.quit()
    sys.exit()

# 开始游戏
if __name__ == "__main__":
    game_loop()