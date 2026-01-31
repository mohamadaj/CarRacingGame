# -*- coding: utf-8 -*-
"""
Created on Thu Apr  3 22:22:46 2025

@author: Muhammad Ajouz
"""

import socket
import threading
import hashlib
import re
global port
global car
import sqlite3
import time
import pygame
import sys
global LEV
import login_signup
import json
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
def get_name_from_username(username):
    with sqlite3.connect("Car_racing_game.db") as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM userInfo WHERE username = ?", (username,))
        result = cursor.fetchone()
        if result:
            return result[0]  # Return the name
        else:
            return None  # Username not found
def check_username_exists(username):
    with sqlite3.connect("Car_racing_game.db") as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT 1 FROM userInfo WHERE username = ?", (username,))
        result = cursor.fetchone()
        return result is not None
def increment_win(username):
    with sqlite3.connect("Car_racing_game.db") as conn:
        cursor = conn.cursor()
        # Make sure the user exists in the wins table
        cursor.execute("SELECT counter FROM wins WHERE username = ?", (username,))
        result = cursor.fetchone()
        if result is not None:
            cursor.execute("UPDATE wins SET counter = counter + 1 WHERE username = ?", (username,))
            conn.commit()
            return True
        else:
            print("Username not found in wins table")
            return False
# Creating the socket used to communicate with the server
def create_socket():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(("10.169.59.209", 8005))
    return client

# start by taking in the username and port number that the player will use
def log_in_or_reg(client):
    while True:
        message=client.recv(1024).decode('utf-8')
        print(message)
        choice = input("register/log in: ").lower()
        print()
        client.send(choice.encode('utf-8'))
        
        if choice.lower()=='register':
            register(client)
            msg = client.recv(1024).decode('utf-8') #either created or failed
            '''if msg == "Please enter the 6-digit-verification code you received by email.":
                print(msg)
                print()
                code = input("Code: ")
                client.send(code.encode('utf-8'))'''
                #msg = client.recv(1024).decode('utf-8')
            if msg == "Account verified. Please log in with your new account.":
                    print(msg)
                    print()
                    response,name = login(client)
                    name = get_name_from_username(name)
                    if "login successful." in response:
                        return port,name
                    else:
                        print(response)
                        continue
            else:
                    print(msg)
                    continue ##repeat loop
        elif choice.lower()=="log in":
            response,name = login(client)
            name = get_name_from_username(name)
            if "login successful." in response:
                return port,name
            else:
                print(response)
                continue
        else:
            print("INVALID CHOICE")
            '''make sure server side resends msg for login and reg'''
def register(client,user,mail,name,password):
    '''user reg, if username is taken ask user to try a diff one'''
    print("Register a new account")
    m=client.recv(1024).decode('utf-8')
    client.send("register".encode('utf-8'))
    time.sleep(0.1)
    namee = validatename(name) #
    print()
    email = validateEmail(mail)  
    print()
    username = validateusername(user).strip() 
    print()
    passwordd = validatePassword(password)
    hashed_password = hash_password(password)
    print()
    if namee!=name:
        return namee
    elif email!=mail:
        return email
    elif username!=user:
        return username
    elif passwordd!=password:
        return passwordd
    client.send(name.encode('utf-8'))
    time.sleep(0.1)
    client.send(email.encode('utf-8'))
    time.sleep(0.1)
    client.send(username.encode('utf-8'))
    time.sleep(0.1)
    client.send(hashed_password.encode('utf-8'))
    print()
    try:
        print("HI")
        msg = client.recv(1024).decode('utf-8')
        print(msg)
        return msg
    except Exception as e:
        return f"Error during registration: {str(e)}",False
def login(client,user,password): 
    '''user login'''
    global port
    global car
    m=client.recv(1024).decode('utf-8')
    print("Log in to your account")
    client.send("log in".encode('utf-8'))
    time.sleep(0.1)
    username = user.strip()
    print()
    password = password #:) 350 is fun!
    hashed_password = hash_password(password)

    # Send login details to server
    client.send(username.encode('utf-8'))  
    time.sleep(0.15)
    client.send(hashed_password.encode('utf-8'))
    try:
        response = client.recv(1024).decode('utf-8')
        if "login successful" in response:
            print(response)
            port = client.recv(1024).decode('utf-8')
            print(port)
            return response,username,port
        return response, False,0
    except Exception as e:
        return  f"Error during login: {str(e)}",False,0
#VALIDATION AND HASHING
def validatePassword(passs):
    '''Checks if password meets conditions'''
    while True:
        password = passs.strip()
        if len(password) >= 8 and any(c.isupper() for c in password): # at least one upper and more than 8
            return password
        else:
            return "Password must be at least 8 characters long and include at least one uppercase letter."
        
        
def validatename(name):
     '''Checks if name meets conditions'''
     while True:
         name= name.strip()
         if name==" ":
             return "Invalid name format, please try again."
         else:
             return name 
        
        
def validateusername(user):
     '''Checks if username meets conditions'''
     while True:
         username=user.lower().strip()
         if check_username_exists(user.lower()):
             return "Username already taken! Try another one"
         if len(username)==0:
             return "Invalid username format, please try again."
         else:
             return username 
        
def hash_password(password): 
    '''encrypts the password for user safety'''
    hash_object = hashlib.sha256()
    hash_object.update(password.encode('utf-8'))
    return hash_object.hexdigest()


def validateEmail(mail):
    '''Check if email is valid in aub email format'''
    while True:
        email = mail.lower().strip()
        if len(email) != 0:
            if re.match(r"[^@]+@mail\.aub\.edu$", email): 
                return mail
            else:
                return "Invalid email format, please try again."
        else:
            return"Invalid email format, please try again."

def display_users(client):
    global LEV
    # control variables to keep track of the state we are in
    no_players_str = "You are the only player online. Wait for requests from other players."
    request_accepted = False
    client_received = False
    connected = False  # most important one as it breaks the loop
    address = ''
    while not connected:
        state = client.recv(1024).decode('utf-8')  # tells us if there are any players
        step = client.recv(1024).decode('utf-8')  # tells us whether we want to respond to players' requests or send
        # requests to players
        # if we are not yet connected and want to send a request to a player or not
        if not connected and step == "RESPONSE":
            x=client.recv(1024).decode('utf-8')
            data = client.recv(4096)  # Adjust size if needed
            json_str = data.decode('utf-8')
            players_list = json.loads(json_str)  # get the list of available players
            print(x,players_list)
            print(("Enter the player's username you want to play with or Enter No:"))
            choice = login_signup.display_players_screen(players_list)
            if choice==False:
                return False,"AI"
            print(choice)
            players=None
            client.send(choice.encode('utf-8'))  # send choice or no
            if choice != "No": 
                opp_name=choice
                print("Which Level?: ")
                level_choice = display_levels()
                LEV=level_choice
                LEV=int(LEV)
                print("LEVEL: ",level_choice)
                level_choice=str(level_choice)
            if choice!="No": client.send(level_choice.encode('utf-8'))
            msg = client.recv(1024).decode('utf-8')  # response from the server
            if msg[:2] == "OK":  # request was accepted
                request_accepted = True
                connected = True
                # in case two players send request to one another in the same time, we consider that they want to play
                # with one another and server chooses which one initiates the connection
                if msg[2:] != "_RECV":
                    # if we get here, then this player initiates the connection and receives address of other player
                    temp = msg[2:].split(',')
                    address = (temp[0], int(temp[1]))
                    print(f"Connecting to player {choice} at address: ", address)
                else:
                    # if we get here, this player receives a connection request
                    print(f"You will be playing with player {choice}")
            else:  # request was not accepted or error occurred
                print(msg)
    
        # if we are not yet connected and received requests from other players
        
        if not connected and step == "REQUESTS":
            while not client_received:  # in case we received multiple requests, we reply to them one by one
                request = client.recv(1024).decode('utf-8')  # receives player username or NONE message
                if request!=None:
                    opp_name=request[6:]
                level_req=client.recv(1024).decode('utf-8')
                LEV=level_req
                if request[:6] == "PLAYER":
                    # accepting or rejecting a player's request
                    print(f"Do you want to play with {request[6:]}? (Enter Yes or No): ", "Level Requested: ",level_req)
                    response = login_signup.display_confirmation_screen((f"{request[6:]}"), LEV)
                    if response == "Yes":
                        client_received = True
                        connected = True
                        print(f"You will be playing with player {request[6:]}")
                    client.send(response.encode('utf-8'))
                if request == "NONE":  # if no more requests, break the loop
                    break
    opp_name = get_name_from_username(opp_name)
    if msg[2:] != "_RECV":
        return address, opp_name  # Return role
    else:
        return None, opp_name   # Return role

    # regular peer-to-peer code. The player that received the address of the other sends the connection request while the
    # other receives it. Both players will run a client and server thread.
def client_thread(destination, sender, send_queue, recv_queue):
    if destination != '':
        time.sleep(0.4)
        sender.connect(destination)
        try:
            while True:
                if not send_queue.empty():
                    message = send_queue.get()
                    sender.send(message.encode('utf-8'))

                sender.settimeout(0.1)
                try:
                    data = sender.recv(1024).decode('utf-8')
                    if data:
                        recv_queue.put(data)
                except socket.timeout:
                    continue
        except Exception as e:
            print(f"[CLIENT ERROR] {e}")
        finally:
            sender.close()


def server_thread(port_num, server, send_queue, recv_queue):
    #server.bind(("0.0.0.0", port_num))  # use "0.0.0.0" for accessibility
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    try:
        server.bind(("0.0.0.0", port_num))
    except OSError as e:
        print(f"[SERVER ERROR] bind failed on port {port_num}: {e}")
        return     # bail out if we can’t bind
    server.listen()
    try:
        conn2 = server.accept()[0]
        while True:
            conn2.settimeout(0.1)
            try:
                data = conn2.recv(1024).decode('utf-8')
                if data:
                    recv_queue.put(data)
            except socket.timeout:
                pass

            if not send_queue.empty():
                message = send_queue.get()
                conn2.send(message.encode('utf-8'))
    except Exception as e:
        print(f"[SERVER ERROR] {e}")
    finally:
        server.close()

def car():
    return car
def P2P_client():
    P2P_client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    return P2P_client
def P2P_server():
    P2P_server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    return P2P_server



