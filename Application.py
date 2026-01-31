# -*- coding: utf-8 -*-
"""
Created on Sat Apr 19 11:19:43 2025

@author: Muhammad Ajouz
"""

import pygame
import time
import random
from clin import client_thread, server_thread, P2P_client, P2P_server, create_socket, log_in_or_reg,display_users,get_name_from_username
import threading
import clin
import queue  # to safely exchange data between threads
import json
import sys
import login_signup
import socket
solo=False
send_queue = queue.Queue()
recv_queue = queue.Queue()
client=create_socket()
port,username=login_signup.login_screen("imgs/login.jpg", client)
name=get_name_from_username(username)
port=int(port)
car=login_signup.car
print(car)
address,opp_name=display_users(client) #if address is False, Solo mode
if address == False:
    solo=True
if not solo:
    while True:
        try:
            client_socket=P2P_client()
            server_socket=P2P_server()
            thread1=threading.Thread(target=client_thread, args=(address, client_socket, send_queue, recv_queue))
            thread2=threading.Thread(target=server_thread, args=(port, server_socket, send_queue, recv_queue))
            thread1.start()
            thread2.start()
            print("YEAHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHh")
            break
        except:
            pass
else:
    opponent_car_type = random.choice(["audi","ferrari","mclaren","mercedes","redbull"])
#loading all cars
CAR_IMAGES = {
    "audi": pygame.transform.scale(pygame.image.load("imgs/audi.png"), (80, 130)),
    "ferrari": pygame.transform.scale(pygame.image.load("imgs/ferrari.png"), (80, 130)),
    "mclaren": pygame.transform.scale(pygame.image.load("imgs/mclaren.png"), (80, 130)),
    "mercedes": pygame.transform.scale(pygame.image.load("imgs/mercedes.png"), (80, 130)),
    "redbull": pygame.transform.scale(pygame.image.load("imgs/redbull.png"), (80, 130)),
}

# Load fire-boosted variants (for "UP" acceleration effect)
CAR_FIRE_IMAGES = {
    "audi": pygame.transform.scale(pygame.image.load("imgs/audi_withfire.png"), (80, 130)),
    "ferrari": pygame.transform.scale(pygame.image.load("imgs/ferrari_withfire.png"), (80, 130)),
    "mclaren": pygame.transform.scale(pygame.image.load("imgs/mclaren_withfire.png"), (80, 130)),
    "mercedes": pygame.transform.scale(pygame.image.load("imgs/mercedes_withfire.png"), (80, 130)),
    "redbull": pygame.transform.scale(pygame.image.load("imgs/redbull_withfire.png"), (80, 130)),
}
def increment_winner(name):
    try:
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client.connect(("10.169.59.209", 8005))
        client.send(f"WIN_REPORT:{name}".encode('utf-8'))
        print("Win reported to server.")
    except Exception as e:
        print("Failed to report win:", e)
def display_Music(width=800, height=600):
    pygame.init()
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Music")
    
    font = pygame.font.Font("PressStart2P.ttf", 32)
    clock = pygame.time.Clock()

    # Define song names and their paths
    songs = {
        "Engine Roar": "sounds/sound_track.wav",
        "Speed of Love": "sounds/pop.wav",
        "Drift Out": "sounds/car_drifting.wav",
        "Mario Kart": "sounds/mariokart.wav"
    }

    # Hyperlink texts and positions
    links = list(songs.keys())
    positions = [(220, 220), (220, 280), (220, 340), (220, 400)]

    # Pre-render texts and store rects
    link_renders = []
    for text, pos in zip(links, positions):
        render = font.render(text, True, (0, 50, 255))
        rect = render.get_rect(topleft=pos)
        link_renders.append((text, render, rect))
    
    bg = pygame.image.load("imgs/Music.png")
    bg = pygame.transform.scale(bg, (width, height))
    
    while True:
        screen.blit(bg, (0, 0))

        for text, render, rect in link_renders:
            screen.blit(render, rect)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            elif event.type == pygame.MOUSEBUTTONDOWN:
                for text, _, rect in link_renders:
                    if rect.collidepoint(event.pos):
                        return songs[text]  # ✅ Return file path

        pygame.display.flip()
        clock.tick(30)
        
def display_levels(width=800, height=600):
    pygame.init()
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Choose Your Level")
    font = pygame.font.Font("PressStart2P.ttf", 32)
    clock = pygame.time.Clock()

    # Define the three options and their positions
    options = [
        {"text": "Level 1", "pos": (280, 220), "rect": None, "level": 1},
        {"text": "Level 2", "pos": (280, 290), "rect": None, "level": 2},
        {"text": "Level 3", "pos": (280, 360), "rect": None, "level": 3},
    ]

    bg = pygame.image.load("imgs/Select Your Level.png")
    bg = pygame.transform.scale(bg, (width, height))

    # Precompute the text surfaces and rects
    for opt in options:
        surf = font.render(opt["text"], True, (0, 50, 255))
        rect = surf.get_rect(topleft=opt["pos"])
        opt["surf"] = surf
        opt["rect"] = rect

    while True:
        mouse_pos = pygame.mouse.get_pos()
        mouse_clicked = False

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mouse_clicked = True

        screen.blit(bg, (0, 0))

        for opt in options:
            # if hovering, draw in white; else in blue
            if opt["rect"].collidepoint(mouse_pos):
                color = (255, 255, 255)
                if mouse_clicked:
                    return opt["level"]
            else:
                color = (0, 50, 255)

            # re-render with hover color
            surf = font.render(opt["text"], True, color)
            screen.blit(surf, opt["pos"])

        pygame.display.flip()
        clock.tick(30)
#setting car choice
if car==1:
    current_car_img1 = "audi"
elif car==2:
    current_car_img1 = "ferrari"
elif car ==3:
    current_car_img1 = "mclaren"
elif car ==4:
    current_car_img1 = "mercedes"
else:
    current_car_img1 = "redbull"
    
current_car_img = CAR_IMAGES.get(current_car_img1)
current_car_fire_img = CAR_FIRE_IMAGES.get(current_car_img1)
# -----------------------------------------------------------------
# Initialization and basic settings.
# -----------------------------------------------------------------
pygame.init()
pygame.mixer.init()
# Choose the music first
song_path = display_Music()
pygame.mixer.music.load(song_path)
pygame.mixer.music.play(-1)

# Then choose the level
if solo:
    LEVEL = display_levels()
    print("level",LEVEL)
else:
    LEVEL = clin.LEV
    LEVEL=int(LEVEL)
    print("LEVEL",LEVEL)
WIDTH, HEIGHT = 600, 600  # Full game canvas size.
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Racing Game with Split Screen (Fixed HUD)")

# ─── Load policeman sprites ───────────────────────────────────────────────
POLICEMAN_HAPPY = pygame.transform.scale(
    pygame.image.load("imgs/policeman_happy.png"), (80, 130)
)
POLICEMAN_ANGRY = pygame.transform.scale(
    pygame.image.load("imgs/policeman_angry.png"), (80, 130)
)
# position him just off the left curb (your cars stay ≥ x=100)
road_left = 100
margin    = 10
sprite_w  = POLICEMAN_HAPPY.get_width()
sprite_h  = POLICEMAN_HAPPY.get_height()
POLICEMAN_POS = (
    road_left - sprite_w - margin,
    HEIGHT    - sprite_h   - margin-300
)
# Original fonts for menus.
MAIN_FONT = pygame.font.SysFont("comicsans", 44)
CHAT_FONT = pygame.font.SysFont("comicsans", 30)
FPS = 90

# New smaller fonts for HUD overlays on the scaled halves.
HUD_FONT = pygame.font.SysFont("comicsans", 22)
HUD_SMALL = pygame.font.SysFont("comicsans", 15)

# -----------------------------------------------------------------
# Load and scale images.
# (Adjust file paths as needed.)
# -----------------------------------------------------------------
TRACK = pygame.image.load("imgs/track.png")
TRACK = pygame.transform.scale(TRACK, (WIDTH, HEIGHT))

BORDER = pygame.image.load("imgs/track-border.png")
BORDER = pygame.transform.scale(BORDER, (WIDTH, HEIGHT))

# Load regular car images



health_bar_100 = pygame.image.load("imgs/100%.png")
health_bar_100 = pygame.transform.scale(health_bar_100, (200, 20))
health_bar_75 = pygame.image.load("imgs/75%.png")
health_bar_75 = pygame.transform.scale(health_bar_75, (200, 20))
health_bar_50 = pygame.image.load("imgs/50%.png")
health_bar_50 = pygame.transform.scale(health_bar_50, (200, 20))
health_bar_25 = pygame.image.load("imgs/25%.png")
health_bar_25 = pygame.transform.scale(health_bar_25, (200, 20))
health_bar_0 = pygame.image.load("imgs/0%.png")
health_bar_0 = pygame.transform.scale(health_bar_0, (200, 20))

def get_health_bar_image(health):
    if health >= 76:
        return health_bar_100
    elif health >= 51:
        return health_bar_75
    elif health >= 26:
        return health_bar_50
    elif health >= 11:
        return health_bar_25
    else:
        return health_bar_0

# Updated sizes for obstacles.
BUSH = pygame.image.load("imgs/bush.png")
BUSH = pygame.transform.scale(BUSH, (90, 90))  # increased size for clarity
CONE = pygame.image.load("imgs/cone.png")
CONE = pygame.transform.scale(CONE, (80, 60))     # adjusted size

# Updated heart image size.
HEART_IMG = pygame.image.load("imgs/sanaa-heart.png")
HEART_IMG = pygame.transform.scale(HEART_IMG, (150, 150))  # reduced for clarity

GAME_OVER_IMG = pygame.image.load("imgs/game_over.png")
GAME_OVER_IMG = pygame.transform.scale(GAME_OVER_IMG, (400, 300))

FINISH = pygame.image.load("imgs/finish.png")
FINISH = pygame.transform.scale(FINISH, (350, 100))

# -----------------------------------------------------------------
# Song and Level selection (unchanged).
# -----------------------------------------------------------------
songs = [
    ("Sound Track", "sounds/sound_track.wav"),
    ("Pop", "sounds/pop.wav"),
    ("Drifting", "sounds/car_drifting.wav"),
    ("Mario Kart", "sounds/mariokart.wav")
]

menu_background = pygame.image.load("imgs/Backgroundmusic.png")
menu_background = pygame.transform.scale(menu_background, (WIDTH, HEIGHT))


collision_sound = pygame.mixer.Sound("sounds/collision.wav")
collision_sound.set_volume(1.0)
heart_sound = pygame.mixer.Sound("sounds/heart.wav")
heart_sound.set_volume(1.0)

# -----------------------------------------------------------------
# Game state and settings.
# -----------------------------------------------------------------
# Positions are in the full 600x600 game world.
car_x, car_y = WIDTH // 2 - 25, HEIGHT - 150
car_speed = 5
car_health = 100

# Dummy opponent state (replace with network data).
opponent_car_x, opponent_car_y = WIDTH // 2 - 25, HEIGHT - 150
opponent_health = 100
opponent_car_type = "audi"

obstacles = []  # Each obstacle is a dict with keys: 'pos' and 'type'
hearts = []

last_obstacle_time = time.time()
obstacle_interval = 0.9  # seconds.
last_heart_time = time.time()
heart_interval = 3       # seconds.

heart_collect_time = None
heart_collect_duration = 0.4  # seconds.
player_collision_time = None
collision_duration   = 0.4
GAME_DURATION = 30  # seconds.
game_start_time = time.time()

chat_messages = []
input_text = ""
chat_active = False

finish_threshold = 50

# For vertical background scrolling.
scroll_speed = 2
scroll_y = 0

def display_game_over(result_text):
    WIN.fill((0, 0, 0))
    WIN.blit(GAME_OVER_IMG, (WIDTH//2 - GAME_OVER_IMG.get_width()//2,
                              HEIGHT//2 - GAME_OVER_IMG.get_height()//2))
    text = MAIN_FONT.render(result_text, True, (255, 255, 255))
    WIN.blit(text, (WIDTH//2 - text.get_width()//2,
                    HEIGHT//2 + GAME_OVER_IMG.get_height()//2 + 10))
    pygame.display.update()
    time.sleep(3)

def display_finish(final_car_x, final_car_y):
    WIN.fill((0, 0, 0))
    WIN.blit(TRACK, (0, 0))
    WIN.blit(BORDER, (0, 0))
    finish_x = WIDTH//2 - FINISH.get_width()//2
    finish_y = final_car_y - FINISH.get_height() - 10
    WIN.blit(FINISH, (finish_x, finish_y))
    finished_text = MAIN_FONT.render("You Finished!", True, (255, 255, 255))
    WIN.blit(finished_text, (WIDTH//2 - finished_text.get_width()//2,
                             finish_y - finished_text.get_height() - 10))
    pygame.display.update()
    time.sleep(1)

def draw_chat_box(surface, messages, input_text):
    chat_rect = pygame.Rect(10, HEIGHT - 100, WIDTH - 20, 90)
    pygame.draw.rect(surface, (50, 50, 50), chat_rect)
    pygame.draw.rect(surface, (200, 200, 200), chat_rect, 2)
    y_offset = HEIGHT - 90
    for msg in messages[-3:]:
        rendered_msg = CHAT_FONT.render(msg, True, (255, 255, 255))
        surface.blit(rendered_msg, (20, y_offset))
        y_offset += 25
    input_render = CHAT_FONT.render(input_text, True, (255, 255, 0))
    surface.blit(input_render, (20, HEIGHT - 30))

# -----------------------------------------------------------------
# Main game loop.
# -----------------------------------------------------------------
run = True
clock = pygame.time.Clock()
finished = False
player_collision_time = None
opponent_collision_time = None
player_heart_collect_time = None
opponent_heart_collect_time = None
player_obstacles = []
opponent_obstacles = []
player_hearts = []
opponent_hearts = []

def send_player_state(direction, car_health, player_obstacles, hearts,current_car_img1):
    state = {
        "cmd": direction if direction else "None",
        "health": car_health,
        "obstacles": player_obstacles,
        "hearts": hearts,
        "car": current_car_img1
    }
    send_queue.put(json.dumps(state))
#send_player_state(None, 100, None, None,current_car_img1)
while run:
# Receive opponent state
    opponent_data_updated = False
    opponent_command = None
    
# Receiving block

    if not solo:
        while not recv_queue.empty():
            try:
                data = recv_queue.get()
                state = json.loads(data)
                opponent_command = state.get("cmd")
                opponent_health = state.get("health")
                opponent_obstacles = state.get("obstacles", [])
                opponent_hearts = state.get("hearts", [])
                opponent_car_type = state.get("car")
            except Exception as e:
                opponent_command = None
    else:
        opponent_command = random.choice(["L", "R", "L", "R", "R", "L", None, "U","D"])  # Random AI move
    opponent_car_img = CAR_IMAGES.get(opponent_car_type)
    opponent_car_img_fire = CAR_FIRE_IMAGES.get(opponent_car_type)
                                      
    clock.tick(FPS)
    elapsed_time = time.time() - game_start_time
    if GAME_DURATION - elapsed_time <= 0 or car_health <= 0 or opponent_health <= 0:
        run = False
        break
    remaining_time = max(0, int(GAME_DURATION - elapsed_time))
    if car_y <= finish_threshold:
        finished = True
        run = False
        break

    # Handle events (quit and chat).
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        elif event.type == pygame.KEYDOWN:
            if chat_active:
                if event.key == pygame.K_RETURN:
                    if input_text.strip() != "":
                        chat_messages.append(input_text)
                    input_text = ""
                    chat_active = False
                elif event.key == pygame.K_BACKSPACE:
                    input_text = input_text[:-1]
                else:
                    input_text += event.unicode
            else:
                if event.key == pygame.K_c:
                    chat_active = True
    if chat_active:
        WIN.fill((0, 0, 0))
        draw_chat_box(WIN, chat_messages, input_text)
        pygame.display.update()
        continue

    # Update vertical scrolling.
    scroll_y += scroll_speed
    if scroll_y >= HEIGHT:
        scroll_y -= HEIGHT

    # Generate obstacles and hearts.
    if time.time() - last_obstacle_time > obstacle_interval:
        new_obstacle = {
            'pos': (random.randint(150, WIDTH - 200), -40),
            'type': random.choice(['bush', 'cone'])
        }
        player_obstacles.append(new_obstacle)
        last_obstacle_time = time.time()
        if solo:
            opp_obstacle = {
                'pos': (random.randint(150, WIDTH - 200), -40),
                'type': random.choice(['bush', 'cone'])
            }
            opponent_obstacles.append(opp_obstacle)


    if time.time() - last_heart_time > heart_interval:
        new_heart = {
            'pos': (random.randint(150, WIDTH - 200), -40)
        }
        player_hearts.append(new_heart)
        last_heart_time = time.time()

    car_rect = pygame.Rect(car_x, car_y, current_car_img.get_width(), current_car_img.get_height())
    opponent_rect = pygame.Rect(opponent_car_x, opponent_car_y, current_car_img.get_width(), current_car_img.get_height())

    # Update obstacles.
    for obstacle in player_obstacles[:]:
        x, y = obstacle['pos']
        obstacle['pos'] = (x, y + 5)
        if obstacle['pos'][1] > HEIGHT:
            player_obstacles.remove(obstacle)
            continue
        obstacle_rect = pygame.Rect(obstacle['pos'][0], obstacle['pos'][1], 40, 40)
        
        if car_rect.colliderect(obstacle_rect):
            collision_sound.play()
            damage = 10 if LEVEL == 1 else 20 if LEVEL == 2 else 25
            car_health = max(car_health - damage, 0)
            player_collision_time = time.time()   
            player_obstacles.remove(obstacle)

# Then, check opponent collision separately
    for obstacle in opponent_obstacles[:]:
        x, y = obstacle['pos']
        obstacle['pos'] = (x, y + 5)
        if obstacle['pos'][1] > HEIGHT:
            opponent_obstacles.remove(obstacle)
            continue
        obstacle_rect = pygame.Rect(obstacle['pos'][0], obstacle['pos'][1], 40, 40)
        
        if opponent_rect.colliderect(obstacle_rect):
            opponent_obstacles.remove(obstacle)
            if solo:
                opponent_health = max(opponent_health - (10 if LEVEL == 1 else 20 if LEVEL == 2 else 25), 0)
                opponent_collision_time = time.time()



    # Update hearts.
    for heart in player_hearts[:]:
        x, y = heart['pos']
        heart['pos'] = (x, y + 5)
        if heart['pos'][1] > HEIGHT:
            player_hearts.remove(heart)
            continue
    
        heart_rect = pygame.Rect(heart['pos'][0], heart['pos'][1], HEART_IMG.get_width(), HEART_IMG.get_height())
        car_center = (car_x + current_car_img.get_width() / 2, car_y + current_car_img.get_height() / 2)
    
        if heart_rect.collidepoint(car_center):
            heart_sound.play()
            car_health = min(car_health + 10, 100)
            player_heart_collect_time = time.time()
            player_hearts.remove(heart)
    for heart in opponent_hearts[:]:
        x, y = heart['pos']
        heart['pos'] = (x, y + 5)
        if heart['pos'][1] > HEIGHT:
            opponent_hearts.remove(heart)
            continue
    
        heart_rect = pygame.Rect(heart['pos'][0], heart['pos'][1], HEART_IMG.get_width(), HEART_IMG.get_height())
        opp_center = (opponent_car_x + current_car_img.get_width() / 2, opponent_car_y + current_car_img.get_height() / 2)
    
        if heart_rect.collidepoint(opp_center):
            opponent_hearts.remove(heart)
            opponent_heart_collect_time = time.time()
            if solo:
                opponent_health = min(opponent_health + 10, 100)



    if player_heart_collect_time and time.time() - player_heart_collect_time >= heart_collect_duration:
        player_heart_collect_time = None
    if opponent_heart_collect_time and time.time() - opponent_heart_collect_time >= heart_collect_duration:
        opponent_heart_collect_time = None



    # Player movement.
    direction = None
    keys = pygame.key.get_pressed()
    
    moving_up = keys[pygame.K_UP]
    current_car = current_car_fire_img if moving_up else current_car_img
    
    if keys[pygame.K_LEFT] and car_x > 100:
        car_x -= car_speed
        direction = 'L'
    elif keys[pygame.K_RIGHT] and car_x < WIDTH - 150:
        car_x += car_speed
        direction = 'R'
    elif keys[pygame.K_UP] and car_y > finish_threshold:
        car_y -= car_speed
        direction = 'U'
    elif keys[pygame.K_DOWN] and car_y < HEIGHT - current_car_img.get_height():
        car_y += car_speed
        direction = 'D'
    
    # Always send command + health
    if not solo:
        send_player_state(direction, car_health, player_obstacles, player_hearts,current_car_img1)

    # Dummy opponent update (replace with your networking code).
    # Example incoming command for opponent
    '''opponent_command = random.choice(["L", "R", "U", "D", None])  # Replace this with real input

    if opponent_command == "L" and opponent_car_x > 100:
        opponent_car_x -= car_speed
    elif opponent_command == "R" and opponent_car_x < WIDTH - 150:
        opponent_car_x += car_speed
    elif opponent_command == "U" and opponent_car_y > finish_threshold:
        opponent_car_y -= car_speed
    elif opponent_command == "D" and opponent_car_y < HEIGHT - MCLAREN.get_height():
        opponent_car_y += car_speed'''
    if opponent_command == "L" and opponent_car_x > 100:
        opponent_car_x -= car_speed
    elif opponent_command == "R" and opponent_car_x < WIDTH - 150:
        opponent_car_x += car_speed
    elif opponent_command == "U" and opponent_car_y > finish_threshold:
        opponent_car_y -= car_speed
    elif opponent_command == "D" and opponent_car_y < HEIGHT - current_car_img.get_height():
        opponent_car_y += car_speed



    # -----------------------------------------------------------------
    # Render the full game scene (without HUD text) onto off-screen surfaces.
    # -----------------------------------------------------------------
    # Player scene.
    player_game_surface = pygame.Surface((WIDTH, HEIGHT))
    player_game_surface.fill((0, 0, 0))
    player_game_surface.blit(TRACK, (0, scroll_y))
    player_game_surface.blit(TRACK, (0, scroll_y - HEIGHT))
    player_game_surface.blit(BORDER, (0, 0))
    player_game_surface.blit(current_car, (car_x, car_y))
    # draw the cop: angry for collision_duration after a hit, otherwise happy
    if player_collision_time and time.time() - player_collision_time < collision_duration:
        player_game_surface.blit(POLICEMAN_ANGRY, POLICEMAN_POS)
    else:
        player_game_surface.blit(POLICEMAN_HAPPY, POLICEMAN_POS)

    for obstacle in player_obstacles:
        if obstacle['type'] == 'bush':
            player_game_surface.blit(BUSH, obstacle['pos'])
        else:
            player_game_surface.blit(CONE, obstacle['pos'])
    for heart in player_hearts:
        player_game_surface.blit(HEART_IMG, heart['pos'])



    # Opponent scene.
    opponent_current_car = opponent_car_img_fire if opponent_command == "U" else opponent_car_img
    opponent_game_surface = pygame.Surface((WIDTH, HEIGHT))
    opponent_game_surface.fill((0, 0, 0))
    opponent_game_surface.blit(TRACK, (0, scroll_y))
    opponent_game_surface.blit(TRACK, (0, scroll_y - HEIGHT))
    opponent_game_surface.blit(BORDER, (0, 0))
    opponent_game_surface.blit(opponent_current_car, (opponent_car_x, opponent_car_y))
    for obstacle in opponent_obstacles:
        if obstacle['type'] == 'bush':
            opponent_game_surface.blit(BUSH, obstacle['pos'])
        else:
            opponent_game_surface.blit(CONE, obstacle['pos'])
    for heart in opponent_hearts:
        opponent_game_surface.blit(HEART_IMG, heart['pos'])
    #  ADD USERNAME 
    opponent_name_text = HUD_SMALL.render(opp_name, True, (255, 255, 255))
    opponent_game_surface.blit(opponent_name_text, (
        opponent_game_surface.get_width() - opponent_name_text.get_width() - 10,
        5
    ))
    # -----------------------------------------------------------------
    # Scale the full scenes to 300x600 for each view.
    # -----------------------------------------------------------------
    player_view = pygame.transform.scale(player_game_surface, (WIDTH // 2, HEIGHT))
    opponent_view = pygame.transform.scale(opponent_game_surface, (WIDTH // 2, HEIGHT))

    # -----------------------------------------------------------------
    # Overlay HUD text onto the scaled views using smaller fonts.
    # -----------------------------------------------------------------
    # For player's view: Draw the health bar on the left and health percentage below it.
    hud_health_img = get_health_bar_image(car_health)
    player_view.blit(hud_health_img, (10, 25))  # Health bar at (10,10)
    hud_health_text = HUD_FONT.render(f"{car_health}%", True, (255, 255, 255))
    player_view.blit(hud_health_text, (10, 40))  # Health text directly below the bar

    # Timer remains centered at y = 40.
    hud_timer = HUD_FONT.render(f"Time: {remaining_time}s", True, (255, 255, 0))
    player_view.blit(hud_timer, ((player_view.get_width() - hud_timer.get_width()) // 2, 40))
    hud_level = HUD_SMALL.render(f"Level: {LEVEL}", True, (255, 255, 255))
    player_view.blit(hud_level, (10, 5))
    # Add player's username (TOP-RIGHT)
    player_name_text = HUD_SMALL.render(name, True, (255, 255, 255))
    player_view.blit(player_name_text, (player_view.get_width() - player_name_text.get_width() - 10, 5))
    
    # Ephemeral feedback next to the player's car.
    # Since the full scene is 600x600 scaled down by 0.5, use that scale.
    scale_factor = 0.5
    scaled_car_x = int(car_x * scale_factor)
    scaled_car_y = int(car_y * scale_factor)
    if player_collision_time and time.time() - player_collision_time < collision_duration:
        damage_text = "(-10)" if LEVEL == 1 else "(-20)" if LEVEL == 2 else "(-25)"
        coll_text = HUD_FONT.render(damage_text, True, (255, 0, 0))
        player_view.blit(coll_text, (scaled_car_x + 45, scaled_car_y + 10))

        # Adjusted offset to appear directly next to the car.
        player_view.blit(coll_text, (scaled_car_x + 45, scaled_car_y + 10))
    if player_heart_collect_time and time.time() - player_heart_collect_time < heart_collect_duration:
        plus_text = HUD_FONT.render("(+10)", True, (0, 255, 0))
        player_view.blit(plus_text, (scaled_car_x + 45, scaled_car_y + 10))

    
    # For opponent's view: Do the same for the health bar.
    hud_opp_health_img = get_health_bar_image(opponent_health)
    opponent_view.blit(hud_opp_health_img, (10, 25))
    hud_opp_health_text = HUD_FONT.render(f"{opponent_health}%", True, (255, 255, 255))
    opponent_view.blit(hud_opp_health_text, (10, 40))
    hud_opp_timer = HUD_FONT.render(f"Time: {remaining_time}s", True, (255, 255, 0))
    opponent_view.blit(hud_opp_timer, ((opponent_view.get_width() - hud_opp_timer.get_width()) // 2, 40))
    hud_opp_level = HUD_SMALL.render(f"Level: {LEVEL}", True, (255, 255, 255))
    opponent_view.blit(hud_opp_level, (10, 5))
        
    scaled_opp_x = int(opponent_car_x * scale_factor)
    scaled_opp_y = int(opponent_car_y * scale_factor)
    if opponent_collision_time and time.time() - opponent_collision_time < collision_duration:
        damage_text = "(-10)" if LEVEL == 1 else "(-20)" if LEVEL == 2 else "(-25)"
        opp_coll_text = HUD_FONT.render(damage_text, True, (255, 0, 0))
        opponent_view.blit(opp_coll_text, (scaled_opp_x + 45, scaled_opp_y + 10))

    if opponent_heart_collect_time and time.time() - opponent_heart_collect_time < heart_collect_duration:
        opp_plus_text = HUD_FONT.render("(+10)", True, (0, 255, 0))
        opponent_view.blit(opp_plus_text, (scaled_opp_x + 45, scaled_opp_y + 10))

    if player_collision_time and time.time() - player_collision_time >= collision_duration:
        player_collision_time = None
    if opponent_collision_time and time.time() - opponent_collision_time >= collision_duration:
        opponent_collision_time = None

    # -----------------------------------------------------------------
    # Final composition: Swap views so the player's view is on the left.
    # Draw a vertical white divider.
    # -----------------------------------------------------------------
    WIN.blit(opponent_view, (0, 0))          # Opponent view on the left.
    WIN.blit(player_view, (WIDTH // 2, 0))   # Player view on the right.

    pygame.draw.line(WIN, (255, 255, 255), (WIDTH // 2, 0), (WIDTH // 2, HEIGHT), 3)
    # Clean up off-screen obstacles
    player_obstacles = [obs for obs in player_obstacles if obs['pos'][1] <= HEIGHT]
    opponent_obstacles = [obs for obs in opponent_obstacles if obs['pos'][1] <= HEIGHT]

    pygame.display.update()


# -----------------------------------------------------------------
# End-of-game screens.
# -----------------------------------------------------------------
# Determine result
result_text = "Game Over!"

if car_health <= 0 and opponent_health <= 0:
    result_text = "Draw! Both crashed!"
elif car_health <= 0:
    result_text = "Loooooser!"
elif opponent_health <= 0:
    result_text = "Winner!"
    increment_winner(username)

elif finished and opponent_car_y <= finish_threshold:
    # Both finished: check who finished closer to top
    if car_y < opponent_car_y:
        result_text = "Winner!"
        increment_winner(username)
    elif car_y > opponent_car_y:
        result_text = "Loooooser!"
    else:
        result_text = "Draw!"
elif finished:
    result_text = "Winner!"
    increment_winner(username)
elif opponent_car_y <= finish_threshold:
    result_text = "Loooooser!"
else:
    # Time ran out: check who has more health
    if car_health > opponent_health:
        result_text = "Winner!"
        increment_winner(username)
    elif car_health < opponent_health:
        result_text = "Loooooser!"
    else:
        result_text = "Draw!"

display_finish(car_x, car_y)
time.sleep(1)
display_game_over(result_text)


pygame.quit()