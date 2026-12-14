from screen import Screen
import Keyboard
import time
import sys
import random

def setup_stdout() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.stdout.write("\033[?25l\033[2J\033[H")
    sys.stdout.flush()


def teardown_stdout() -> None:
    sys.stdout.write("\033[?25h")
    sys.stdout.flush()

MAP_WIDTH = 30
MAP_HEIGHT = 15
MAP = ''
MAP += '##############################'
MAP += '#                            #'
MAP += '#                            #'
MAP += '#                            #'
MAP += '#                            #'
MAP += '#                            #'
MAP += '#                            #'
MAP += '#                            #'
MAP += '#                            #'
MAP += '#                            #'
MAP += '#                            #'
MAP += '#                            #'
MAP += '#                            #'
MAP += '#                            #'
MAP += '##############################'
map = Screen(MAP_WIDTH, MAP_HEIGHT)

SCREEN_WIDTH = 30
SCREEN_HEIGHT = 15
is_running = True
quit_requested = False

def spawn_apple_position()->None|tuple[int,int]:
    if len(snake_body) == (MAP_WIDTH-2) * (MAP_HEIGHT-2):
        return None
    regen = False
    while True:
        new_x = random.randint(1,MAP_WIDTH-2)
        new_y = random.randint(1,MAP_HEIGHT-2)
        for x,y in snake_body:
            if x == new_x and y == new_y:
                regen = True
                break
        if regen:
            continue
        return new_x,new_y

def collide_body()-> bool:
    snake_head_x,snake_head_y = snake_body[0]
    for x,y in snake_body[1:]:
        if snake_head_x == x and snake_head_y == y:
            return True
    return False

snake_angle = 0
snake_head = '>'
snake_body = [(15,7)]
apple_x,apple_y = spawn_apple_position()
apple_glyph = '@'
screen = Screen(SCREEN_WIDTH, SCREEN_HEIGHT)
can_change = True
change_time = 0
apple_count = 0
game_over = False

def map_at(x, y) -> str:
    return MAP[y * MAP_WIDTH + x]

def draw_map(screen: Screen, map: Screen):
    for y in range(MAP_HEIGHT):
        for x in range(MAP_WIDTH):
            screen.set_cell(x, y, map_at(x, y))
    for y in range(MAP_HEIGHT):
        for x in range(MAP_WIDTH):
            if cell := map.get_cell(x, y):
                if cell == "" or cell == " ":
                    continue 
                screen.set_cell(x, see_screen(y)-1, cell)

def draw_snake(screen):
    screen.set_cell(int(snake_body[0][0]),int(see_screen(snake_body[0][1])),snake_head)
    for body in snake_body[1:]:
        screen.set_cell(int(body[0]),int(see_screen(body[1])),'*')

def draw_apple(screen):
    screen.set_cell(apple_x,see_screen(apple_y),apple_glyph)

def draw_gameover(screen:Screen):
    global game_over
    if game_over:
        screen.draw(MAP_WIDTH//2,MAP_HEIGHT//2,'game over')

def draw_gamewin(screen:Screen):
    if spawn_apple_position() == None:
        screen.draw(MAP_WIDTH//2,MAP_HEIGHT//2,'game win')

def see_screen(y):
    return (MAP_HEIGHT-1) - y

def delta_step(angle):
    global snake_head
    if angle == 0:
        snake_head = '^'
        return 0,1
    elif angle == 1:
        snake_head = '>'
        return 1,0
    elif angle == 2:
        snake_head = 'v'
        return 0,-1
    elif angle == 3:
        snake_head = '<'
        return -1,0
# 게임 생명 주기
def game_reset():
    reset_snake()
    reset_apple()
    reset_game_state()

def game_fixed_update(fixed_delta_time):
    snake_collided = fixed_update_snake(fixed_delta_time)
    fixed_update_apple(snake_collided)
    fixed_update_game_state(snake_collided)

def game_update(delta_time):
    update_game_state(delta_time)
    update_snake(delta_time)
    
    # global can_change, change_time, is_running, quit_requested, game_over, snake_angle, snake_body, apple_x, apple_y
    # if quit_requested or game_over or spawn_apple_position() == None:
    #     is_running = False
    #     return
    # now_time = time.perf_counter()
    # delta_time = now_time - change_time
    # if can_change == False:
    #     if delta_time > 0.22:
    #         can_change = True
    #         change_time = 0
    
    # if map_at(int(snake_body[0][0]),int(snake_body[0][1])) == '#' or collide_body():
    #     game_over = True
    #     time.sleep(0.3)
    
    # if int(snake_body[0][0]) == apple_x and int(snake_body[0][1]) == apple_y:
    #     snake_body.insert(0,(apple_x,apple_y))
    #     apple_x,apple_y = spawn_apple_position()

    # dx, dy = delta_step(snake_angle)
    # head_x,head_y = snake_body[0]
    # snake_body.insert(0,(head_x+dx,head_y+dy))
    # snake_body.pop()

    # if Keyboard.escape_down(): quit_requested = True
    # if can_change == True:
    #     if Keyboard.key_down('a'):
    #         snake_angle = (snake_angle - 1) % 4
    #         can_change = False
    #         change_time += time.perf_counter()

    #     if Keyboard.key_down('d'):
    #         snake_angle = (snake_angle + 1) % 4
    #         can_change = False
    #         change_time += time.perf_counter()

def game_draw(screen: Screen):
    draw_map(screen,map)
    draw_snake(screen)
    draw_apple(screen)
    draw_gameover(screen)
    draw_gamewin(screen)
# 게임 루프
def game_loop():
    prev_frame_begin = 0
    fixed_acc = 0
    Keyboard.reset_input()
    screen.clear()
    game_reset()
    
    prev_frame_begin = time.perf_counter()
    while is_running:
        curr_frame_begin = time.perf_counter()
        delta_time = curr_frame_begin - prev_frame_begin
        prev_frame_begin = curr_frame_begin
        
        Keyboard.process_input()
        
        fixed_acc += delta_time
        fixed_step = 0.03125
        while is_running and fixed_acc + 1e-9 >= fixed_step:
            game_fixed_update(fixed_step)
            fixed_acc = max(0,fixed_acc-fixed_step)
        
        game_update(delta_time)
        
        screen.clear()
        game_draw(screen)
        screen.display()
        
        curr_frame_end = time.perf_counter()
        frame_time = curr_frame_end - curr_frame_begin
        target_frame = 0.1
        sleep_time = target_frame - frame_time
        if is_running and sleep_time > 0:
            time.sleep(sleep_time)
# 실행 진입점

def main():
    try:
        setup_stdout()
        game_loop()
    finally:
        teardown_stdout()

if __name__ == '__main__':
    main()