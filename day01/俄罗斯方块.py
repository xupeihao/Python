import pygame
import random
import sys

# 初始化pygame
pygame.init()

# 设置窗口大小和标题
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
GRID_SIZE = 27  # 减小格子大小以便完整显示底部行
GRID_WIDTH = 10
GRID_HEIGHT = 20

# 计算游戏区域位置
GAME_AREA_LEFT = (SCREEN_WIDTH - GRID_WIDTH * GRID_SIZE) // 2
GAME_AREA_TOP = 40  # 略微下移游戏区域

# 设置颜色
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
CYAN = (0, 255, 255)
MAGENTA = (255, 0, 255)
YELLOW = (255, 255, 0)
ORANGE = (255, 165, 0)
GRAY = (128, 128, 128)

# 定义方块形状和颜色
SHAPES = [
    # I 形
    [[1, 1, 1, 1]],
    # J 形
    [[1, 0, 0], [1, 1, 1]],
    # L 形
    [[0, 0, 1], [1, 1, 1]],
    # O 形
    [[1, 1], [1, 1]],
    # S 形
    [[0, 1, 1], [1, 1, 0]],
    # T 形
    [[0, 1, 0], [1, 1, 1]],
    # Z 形
    [[1, 1, 0], [0, 1, 1]]
]

# 方块颜色
SHAPE_COLORS = [CYAN, BLUE, ORANGE, YELLOW, GREEN, MAGENTA, RED]

# 设置字体（减小字体大小避免遮挡视线）
pygame.font.init()
font = pygame.font.SysFont("simhei", 24)
large_font = pygame.font.SysFont("simhei", 40)

# 创建游戏窗口
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("俄罗斯方块")

# 时钟控制游戏速度
clock = pygame.time.Clock()

# 初始化游戏网格
def create_grid(locked_positions={}):
    grid = [[BLACK for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]
    
    # 填充已锁定的方块
    for y in range(GRID_HEIGHT):
        for x in range(GRID_WIDTH):
            if (x, y) in locked_positions:
                grid[y][x] = locked_positions[(x, y)]
    
    return grid

# 获取方块形状
def get_shape():
    return Shape(random.randint(0, len(SHAPES) - 1), SHAPES, SHAPE_COLORS)

# 方块类
class Shape:
    def __init__(self, shape_idx, shapes, colors):
        self.shape = shapes[shape_idx]
        self.color = colors[shape_idx]
        self.x = GRID_WIDTH // 2 - len(self.shape[0]) // 2
        self.y = 0
    
    # 旋转方块
    def rotate(self):
        # 转置矩阵实现旋转
        self.shape = [list(row) for row in zip(*self.shape[::-1])]
    
    # 获取方块的格子位置
    def get_positions(self):
        positions = []
        for y, row in enumerate(self.shape):
            for x, cell in enumerate(row):
                if cell:
                    positions.append((self.x + x, self.y + y))
        return positions

# 绘制网格
def draw_grid(surface, grid):
    for y in range(GRID_HEIGHT):
        for x in range(GRID_WIDTH):
            rect = pygame.Rect(GAME_AREA_LEFT + x * GRID_SIZE, GAME_AREA_TOP + y * GRID_SIZE, GRID_SIZE, GRID_SIZE)
            pygame.draw.rect(surface, grid[y][x], rect)
            pygame.draw.rect(surface, GRAY, rect, 1)  # 绘制网格线

# 绘制当前方块
def draw_current_shape(surface, shape):
    for pos in shape.get_positions():
        rect = pygame.Rect(GAME_AREA_LEFT + pos[0] * GRID_SIZE, GAME_AREA_TOP + pos[1] * GRID_SIZE, GRID_SIZE, GRID_SIZE)
        pygame.draw.rect(surface, shape.color, rect)
        pygame.draw.rect(surface, WHITE, rect, 1)  # 绘制边框

# 检查方块是否有效（不超出边界且不与已锁定方块重叠）
def valid_space(shape, grid):
    for pos in shape.get_positions():
        x, y = pos
        if x < 0 or x >= GRID_WIDTH or y >= GRID_HEIGHT:
            return False
        if y >= 0 and grid[y][x] != BLACK:
            return False
    return True

# 清除完整的行并返回消除的行数
def clear_rows(grid, locked):
    rows_cleared = 0
    # 从底部向上检查每行
    for y in range(GRID_HEIGHT - 1, -1, -1):
        # 检查当前行是否全满
        if BLACK not in grid[y]:
            rows_cleared += 1
            # 清除当前行
            for x in range(GRID_WIDTH):
                del locked[(x, y)]
            # 将上面的方块下移
            for y2 in range(y, 0, -1):
                for x in range(GRID_WIDTH):
                    if (x, y2 - 1) in locked:
                        locked[(x, y2)] = locked[(x, y2 - 1)]
                        del locked[(x, y2 - 1)]
    return rows_cleared

# 显示分数
def draw_score(surface, score):
    score_text = font.render(f"分数: {score}", True, WHITE)
    surface.blit(score_text, (GAME_AREA_LEFT + GRID_WIDTH * GRID_SIZE + 20, GAME_AREA_TOP + 30))

# 显示下一个方块预览
def draw_next_shape(surface, next_shape):
    next_text = font.render("下一个:", True, WHITE)
    surface.blit(next_text, (GAME_AREA_LEFT + GRID_WIDTH * GRID_SIZE + 20, GAME_AREA_TOP + 90))
    
    # 计算预览位置，使其居中
    shape_width = len(next_shape.shape[0]) * GRID_SIZE
    shape_height = len(next_shape.shape) * GRID_SIZE
    preview_left = GAME_AREA_LEFT + GRID_WIDTH * GRID_SIZE + 20 + (150 - shape_width) // 2
    preview_top = GAME_AREA_TOP + 120
    
    # 绘制预览方块
    for y, row in enumerate(next_shape.shape):
        for x, cell in enumerate(row):
            if cell:
                rect = pygame.Rect(preview_left + x * GRID_SIZE, preview_top + y * GRID_SIZE, GRID_SIZE, GRID_SIZE)
                pygame.draw.rect(surface, next_shape.color, rect)
                pygame.draw.rect(surface, WHITE, rect, 1)

# 显示游戏结束界面
def draw_game_over(surface, score):
    # 创建半透明遮罩
    overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
    overlay.set_alpha(150)
    overlay.fill(BLACK)
    surface.blit(overlay, (0, 0))
    
    # 显示游戏结束文字
    game_over_text = large_font.render("游戏结束！", True, RED)
    text_rect = game_over_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50))
    surface.blit(game_over_text, text_rect)
    
    # 显示最终分数
    score_text = font.render(f"最终分数: {score}", True, WHITE)
    score_rect = score_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
    surface.blit(score_text, score_rect)
    
    # 显示重新开始提示
    restart_text = font.render("按R键重新开始", True, WHITE)
    restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50))
    surface.blit(restart_text, restart_rect)

# 显示游戏帮助信息
def draw_help(surface):
    help_texts = [
        "方向键左右: 移动方块",
        "方向键下: 加速下落",
        "方向键上: 旋转方块",
        "空格键: 直接下落到底部",
        "P键: 暂停游戏"
    ]
    
    for i, text in enumerate(help_texts):
        help_text = font.render(text, True, WHITE)
        surface.blit(help_text, (GAME_AREA_LEFT - 250, GAME_AREA_TOP + 30 + i * 35))

# 游戏主循环
def main():
    # 游戏变量初始化
    locked_positions = {}
    grid = create_grid(locked_positions)
    
    current_shape = get_shape()
    next_shape = get_shape()
    
    game_over_flag = False
    paused = False
    score = 0
    
    # 控制方块自动下落的计时器
    fall_time = 0
    fall_speed = 0.5  # 秒
    level_time = 0
    
    # 游戏主循环
    while not game_over_flag:
        # 更新网格
        grid = create_grid(locked_positions)
        
        # 计算时间
        fall_time += clock.get_rawtime()
        level_time += clock.get_rawtime()
        clock.tick()
        
        # 根据时间加速游戏
        if level_time / 1000 > 5:  # 每5秒加速一次
            level_time = 0
            if fall_speed > 0.12:  # 最快速度限制
                fall_speed -= 0.02
        
        # 方块自动下落
        if fall_time / 1000 > fall_speed:
            fall_time = 0
            current_shape.y += 1
            if not valid_space(current_shape, grid) and current_shape.y > 0:
                current_shape.y -= 1
                # 锁定当前方块
                for pos in current_shape.get_positions():
                    p = (pos[0], pos[1])
                    locked_positions[p] = current_shape.color
                # 清除完整的行并更新分数
                rows_cleared = clear_rows(grid, locked_positions)
                score += rows_cleared * 100
                # 更新网格
                grid = create_grid(locked_positions)
                # 切换到下一个方块
                current_shape = next_shape
                next_shape = get_shape()
                # 检查游戏是否结束
                if not valid_space(current_shape, grid):
                    game_over_flag = True
        
        # 事件处理
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_p:
                    paused = not paused
                
                if not paused and not game_over_flag:
                    if event.key == pygame.K_LEFT:
                        current_shape.x -= 1
                        if not valid_space(current_shape, grid):
                            current_shape.x += 1
                    elif event.key == pygame.K_RIGHT:
                        current_shape.x += 1
                        if not valid_space(current_shape, grid):
                            current_shape.x -= 1
                    elif event.key == pygame.K_DOWN:
                        current_shape.y += 1
                        if not valid_space(current_shape, grid):
                            current_shape.y -= 1
                    elif event.key == pygame.K_UP:
                        # 旋转方块
                        current_shape.rotate()
                        if not valid_space(current_shape, grid):
                            # 如果旋转后无效，尝试移动方块使其有效
                            for _ in range(3):  # 尝试3次旋转回到原方向
                                current_shape.rotate()
                    elif event.key == pygame.K_SPACE:
                        # 直接下落到底部
                        while valid_space(current_shape, grid):
                            current_shape.y += 1
                        current_shape.y -= 1  # 回退一格，因为上面的循环会多走一步
                        
                        # 锁定当前方块
                        for pos in current_shape.get_positions():
                            p = (pos[0], pos[1])
                            locked_positions[p] = current_shape.color
                        # 清除完整的行并更新分数
                        rows_cleared = clear_rows(grid, locked_positions)
                        score += rows_cleared * 100
                        # 更新网格
                        grid = create_grid(locked_positions)
                        # 切换到下一个方块
                        current_shape = next_shape
                        next_shape = get_shape()
                        # 检查游戏是否结束
                        if not valid_space(current_shape, grid):
                            game_over_flag = True
                
                # 游戏结束后按R键重新开始
                if game_over_flag and event.key == pygame.K_r:
                    main()
        
        # 绘制游戏界面
        screen.fill(BLACK)
        
        # 绘制标题
        title = large_font.render("俄罗斯方块", True, WHITE)
        screen.blit(title, (GAME_AREA_LEFT + (GRID_WIDTH * GRID_SIZE - title.get_width()) // 2, 5))
        
        # 绘制网格和方块
        draw_grid(screen, grid)
        draw_current_shape(screen, current_shape)
        
        # 绘制分数和下一个方块
        draw_score(screen, score)
        draw_next_shape(screen, next_shape)
        
        # 绘制游戏帮助信息
        draw_help(screen)
        
        # 如果游戏暂停，显示暂停信息
        if paused:
            pause_text = large_font.render("游戏暂停", True, YELLOW)
            pause_rect = pause_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            screen.blit(pause_text, pause_rect)
        
        # 如果游戏结束，显示游戏结束界面
        if game_over_flag:
            draw_game_over(screen, score)
        
        # 更新显示
        pygame.display.update()

# 开始游戏
if __name__ == "__main__":
    main()