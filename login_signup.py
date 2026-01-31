import pygame
import sys
import clin
import time
import threading
global request_accepted
global client_received    
global connected
global opp_name
global level_req
global car
#from untitled5 import level_selection_menu
socket_lock = threading.Lock()
dark_blue = (0, 0, 139)  # Dark blue color
black = (0, 0, 0)
car_images = [
    "imgs/ferrari.png",
    "imgs/audi.png",
    "imgs/mercedes.png",
    "imgs/mclaren.png",
    "imgs/redbull.png"
]
WIDTH = 600
HEIGHT = 600
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
def level_selection_menu():
    level = None
    level_bg = pygame.image.load("imgs/level.png")
    level_bg = pygame.transform.scale(level_bg, (WIDTH, HEIGHT))
    while level is None:
        WIN.blit(level_bg, (0, 0))
        pygame.display.update()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    level = 1
                elif event.key == pygame.K_2:
                    level = 2
                elif event.key == pygame.K_3:
                    level = 3
    return level
def login_screen(image_path, client, width=800, height=600):
    pygame.init()
    clock = pygame.time.Clock()
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Login Screen")

    bg = pygame.image.load(image_path)
    bg = pygame.transform.scale(bg, (width, height))
    font = pygame.font.Font("PressStart2P.ttf", 18)

    white = (255, 255, 255)
    gray = (200, 200, 200)
    active_color = (100, 100, 255)
    link_color = (0, 0, 255)

    username_text = ''
    password_text = ''
    username_rect = pygame.Rect(335, 235, 200, 30)
    password_rect = pygame.Rect(335, 280, 200, 30)
    signup_link_rect = pygame.Rect(350, 347, 100, 32)

    active_box = None
    message = ''

    running = True
    while running:
        screen.blit(bg, (0, 0))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if username_rect.collidepoint(event.pos):
                    active_box = "username"
                elif password_rect.collidepoint(event.pos):
                    active_box = "password"
                elif signup_link_rect.collidepoint(event.pos):
                    signup_screen(client)
                else:
                    active_box = None
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    if username_text.strip() == "" or password_text.strip() == "":
                        message = "Please fill in all fields."
                    else:
                        login_result = clin.login(client, username_text, password_text)

                    # If it's a tuple: (message, username), success
                    if isinstance(login_result, tuple):
                        response, username, port = login_result
                        message = response
                        if username and "login successful" in response.lower():
                            print(" Login success:", response)
                            running = False
                        else:
                            print(" Login failed:", response)
                            password_text = ""
                    # If it's a single string, treat as error
                    else:
                        message = login_result
                        print(" Login failed:", message)
                        password_text = ""


                        # Move to next screen here
                elif event.key == pygame.K_BACKSPACE:
                    if active_box == "username":
                        username_text = username_text[:-1]
                    elif active_box == "password":
                        password_text = password_text[:-1]
                else:
                    if active_box == "username" and len(event.unicode) == 1:
                        username_text += event.unicode
                    elif active_box == "password" and len(event.unicode) == 1:
                        password_text += event.unicode

        pygame.draw.rect(screen, active_color if active_box == "username" else gray, username_rect)
        pygame.draw.rect(screen, active_color if active_box == "password" else gray, password_rect)

        username_surface = font.render(username_text, True, black)
        password_surface = font.render("*" * len(password_text), True, black)
    
        screen.blit(username_surface, (username_rect.x + 5, username_rect.y + 5))
        screen.blit(password_surface, (password_rect.x + 5, password_rect.y + 5))
    
        signup_link_surface = font.render("Sign Up", True, link_color)
        screen.blit(signup_link_surface, (signup_link_rect.x, signup_link_rect.y))
    
        if "Invalid" in message:
            message = "Invalid username and password combination."
            msg_surface = font.render(message, True, dark_blue)
            msg_x = signup_link_rect.x - 300
            msg_y = signup_link_rect.y + signup_link_rect.height -10
            screen.blit(msg_surface, (msg_x, msg_y))
            message1 = "Please try again,"
            msg_x1 = msg_x +300
            msg_y1 = msg_y +30
            msg_surface1 = font.render(message1, True, dark_blue)
            screen.blit(msg_surface1, (msg_x1, msg_y1))
            message2 = "or register!"
            msg_x2 = msg_x1 +150
            msg_y2 = msg_y1 +30
            msg_surface2 = font.render(message2, True, dark_blue)
            screen.blit(msg_surface2, (msg_x2, msg_y2))     
        elif message:
            message1 = "Login Successful!"
            msg_x1 = signup_link_rect.x - 80
            msg_y1 = signup_link_rect.y + signup_link_rect.height -10
            msg_surface1 = font.render(message1, True, dark_blue)
            screen.blit(msg_surface1, (msg_x1, msg_y1))
    
        pygame.display.flip()
        clock.tick(60)
    car_selector_screen(car_images, client)
    pygame.quit()
    return port, username

def signup_screen(client):
    pygame.init()
    clock = pygame.time.Clock()
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Sign Up Screen")

    font = pygame.font.Font("PressStart2P.ttf", 18)

    white = (255, 255, 255)
    gray = (200, 200, 200)
    active_color = (100, 100, 255)

    fields = [
        {"key": "name", "rect": pygame.Rect(290, 219, 300, 28), "text": "", "secret": False},
        {"key": "username", "rect": pygame.Rect(380, 253, 300, 28), "text": "", "secret": False},
        {"key": "email", "rect": pygame.Rect(315, 287, 300, 28), "text": "", "secret": False},
        {"key": "password", "rect": pygame.Rect(380, 321, 300, 28), "text": "", "secret": True},
        {"key": "confirm", "rect": pygame.Rect(445, 355, 300, 28), "text": "", "secret": True}
    ]

    active_box = None
    message = ''

    running = True
    while running:
        bg = pygame.image.load("imgs/signup.jpg")
        bg = pygame.transform.scale(bg, (800, 600))
        screen.blit(bg, (0, 0))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                active_box = None
                for field in fields:
                    if field["rect"].collidepoint(event.pos):
                        active_box = field["key"]
                        break
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    data = {field["key"]: field["text"] for field in fields}
                    if data["password"] != data["confirm"]:
                        message = "Passwords do not match."
                    else:
                        msg = clin.register(client, data["username"], data["email"], data["name"], data["password"])
                        message = msg
                        if "Account verified" in msg:
                            message = "Account verified! Return to login in 5 secs..."
                            msg_surface = font.render(message, True, dark_blue)
                            screen.blit(msg_surface, (100,385))
                            time.sleep(2)
                            message = None
                            return  # go back to login
                elif event.key == pygame.K_BACKSPACE:
                    for field in fields:
                        if field["key"] == active_box:
                            field["text"] = field["text"][:-1]
                else:
                    if active_box:
                        for field in fields:
                            if field["key"] == active_box and len(event.unicode) == 1 and event.unicode.isprintable():
                                field["text"] += event.unicode

        for field in fields:
            pygame.draw.rect(screen, active_color if active_box == field["key"] else gray, field["rect"])
            display_text = "*" * len(field["text"]) if field["secret"] else field["text"]
            text_surface = font.render(display_text, True, black)
            screen.blit(text_surface, (field["rect"].x + 5, field["rect"].y + 5))

        if message:
            msg_surface = font.render(message, True, dark_blue)
            screen.blit(msg_surface, (100, 385))

        pygame.display.flip()
        clock.tick(60)
def car_selector_screen(car_images, client,width=800, height=600):
    global car
    pygame.init()
    clock = pygame.time.Clock()
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Select Your Car")
    
    #car colors
    car_colors = [2, 1, 4 , 3,5]  # Change as needed
    
    #font
    text_font = pygame.font.Font("PressStart2P.ttf", 18)

    # Load and scale background image
    image_path = "imgs/Car - Selection.png"
    bg = pygame.image.load(image_path)
    bg = pygame.transform.scale(bg, (width, height))
    
    # Load and scale car images
    cars = [pygame.image.load(img) for img in car_images]
    cars = [pygame.transform.scale(car, (200, 120)) for car in cars]
    
    # Draw current and next car (during transition)
    center_x = width // 2
    center_y = height // 2
    
    # Draw "Select" hyperlink
    select_text = text_font.render("Select", True, (0, 150, 255))
    select_rect = select_text.get_rect(center=(width // 2, center_y + 100))
    
    arrow_color = (255, 255, 255)
    arrow_font = pygame.font.SysFont(None, 80)

    current_index = 0
    offset = 0
    direction = 0  # -1 for left, 1 for right, 0 for no motion
    animating = False
    anim_speed = 20

    running = True
    while running:
        screen.blit(bg,(0,0))  # background
        
        # Redraw the "Select" hyperlink each frame
        select_text = text_font.render("Select", True, (0, 56, 255))
        select_rect = select_text.get_rect(center=(width // 2, center_y + 100))
        screen.blit(select_text, select_rect)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
                
            if event.type == pygame.KEYDOWN and not animating:
                if event.key == pygame.K_RIGHT and current_index < len(cars) - 1:
                    direction = 1
                    animating = True
                elif event.key == pygame.K_LEFT and current_index > 0:
                    direction = -1
                    animating = True
            if event.type == pygame.MOUSEBUTTONDOWN:
                # Handle car selection
                if select_rect.collidepoint(event.pos):
                    #clin.selected_car(car_colors[current_index],client)
                    car = car_colors[current_index]
                    client.send(str(car).encode('utf-8'))
                    return
        if animating:
            offset += direction * anim_speed
            if abs(offset) >= width:
                current_index += direction
                offset = 0
                animating = False



        current_car = cars[current_index]
        screen.blit(current_car, (center_x - current_car.get_width() // 2 + offset, center_y - current_car.get_height() // 2))

        if animating:
            next_index = current_index + direction
            if 0 <= next_index < len(cars):
                next_car = cars[next_index]
                next_x = center_x + (width * direction)
                screen.blit(next_car, (next_x - next_car.get_width() // 2 + offset, center_y - next_car.get_height() // 2))

        # Draw arrows
        # Conditionally draw arrows
        if current_index > 0:
            left_arrow = arrow_font.render("<", True, arrow_color)
            screen.blit(left_arrow, (50, center_y - 40))
        
        if current_index < len(cars) - 1:
            right_arrow = arrow_font.render(">", True, arrow_color)
            screen.blit(right_arrow, (width - 90, center_y - 40))

        pygame.display.flip()
        clock.tick(60)
#def display_players_screen(client, initial_player_list, width=800, height=600):
def display_players_screen( initial_player_list, width=800, height=600):
    pygame.init()
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Player List")
    font = pygame.font.Font("PressStart2P.ttf", 15)
    button_font = pygame.font.Font("PressStart2P.ttf", 20)
    solo_font = pygame.font.Font("PressStart2P.ttf", 35)

    clock = pygame.time.Clock()

    image_path = "imgs/Choose Opponent.png"
    bg = pygame.image.load(image_path)
    bg = pygame.transform.scale(bg, (width, height))

    player_list = initial_player_list

    def update_players():
        while True:
            time.sleep(3)
            try:
                print("Polling player list...")
                #backend.trial(client)
                time.sleep(0.3)
                #reply2 = backend.display_users(client)
                #print(reply2)
                # print("Got response:", reply1, reply2)
                # with player_list_lock:
                #     player_list[:] = reply1 if reply2 else []
            except Exception as e:
                print("Error updating players:", e)


    # Start background thread
    incoming_request_result = {"go": False, "address": None, "opponent": None}
    #threading.Thread(target=backend.check_for_incoming_requests, args=(client, incoming_request_result), daemon=True).start()


    while True:
        if incoming_request_result["go"]:
            print("incoming request detected!!")
            #opp_name,level_req = backend.get()
            #display_confirmation_screen(opp_name, level_req)
        screen.blit(bg, (0, 0))
        y = 130
        button_rects = []

        # Draw SOLO hyperlink
        solo_text = solo_font.render("SOLO!", True, (0, 75, 255))
        solo_rect = solo_text.get_rect(topright=(width-180, 68))
        screen.blit(solo_text, solo_rect)
        
        # Draw "No" hyperlink
        refresh_font = pygame.font.Font("PressStart2P.ttf", 20)  # Smaller font size
        no_text = refresh_font.render("Refresh/Check for requests", True, (200, 50, 50))
        no_rect = no_text.get_rect(topright=(width - 100, 520))
        screen.blit(no_text, no_rect)


        current_players = list(player_list)

        for player_string in current_players:
            try:
                username, ip, port, car, wins = player_string.split(",")
                info_text = f"Username: {username} | Car: {car} | Wins: {wins}"
                screen.blit(font.render(info_text, True, (0, 75, 255)), (50, y))

                button_text = button_font.render("Request", True, (0, 75, 255))
                button_rect = button_text.get_rect(topleft=(600, y))
                screen.blit(button_text, button_rect)
                button_rects.append((button_rect, username, car, wins))

                y += 35
            except ValueError:
                continue

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if solo_rect.collidepoint(event.pos):
                    print("User wants SOLO!")
                    return False
                if no_rect.collidepoint(event.pos):
                    print("User selected NO")
                    return "No"

                for rect, username, car, wins in button_rects:
                    if rect.collidepoint(event.pos):
                        print(f"Username: {username}, Car: {car}, Wins: {wins}")
                        return username
                        
                        #client.send(username.encode('utf-8'))
                        #client.send(str(level_selection_menu()).encode('utf-8'))
                        
                        

        pygame.display.flip()
        clock.tick(60)
def display_confirmation_screen(player_info, level, width=800, height=600):
    pygame.init()
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Confirm Selection")

    info_font = pygame.font.Font("PressStart2P.ttf", 15)
    level_font = pygame.font.Font("PressStart2P.ttf", 22)
    link_font = pygame.font.Font("PressStart2P.ttf", 30)
    clock = pygame.time.Clock()

    username = player_info.split(",")

    # Rendered texts
    #player_text = info_font.render(f"Username: {username} | Car: {car} | Wins: {wins}", True, (0, 0, 0))
    player_text = info_font.render(f"Username: {username}", True, (0, 75, 255))
    level_text = level_font.render(f"{level}", True, (0, 75, 255))

    confirm_text = link_font.render("CONFIRM!", True, (0, 50, 255))
    no_text = link_font.render("no :)", True, (255, 0, 0))

    confirm_rect = confirm_text.get_rect(center=(width//2 - 150, 450))
    no_rect = no_text.get_rect(center=(width//2 + 150, 450))

    bg = pygame.image.load("imgs/opponent notification.png")
    bg = pygame.transform.scale(bg, (width, height))
    
    while True:
        screen.blit(bg,(0,0))  # white background

        screen.blit(player_text, (170, 190))
        screen.blit(level_text, (210, 323))
        screen.blit(confirm_text, confirm_rect)
        screen.blit(no_text, no_rect)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if confirm_rect.collidepoint(event.pos):
                    print("yes")
                    return "Yes"
                elif no_rect.collidepoint(event.pos):
                    print("no")
                    return("No")

        pygame.display.flip()
        clock.tick(30)
