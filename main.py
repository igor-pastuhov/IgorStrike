import pygame
import random
import json
import os

PROFILE_FILE = "profiles.json"

def load_profiles():
   if not os.path.exists(PROFILE_FILE):
       return {}
   try:
       with open(PROFILE_FILE, "r", encoding="utf-8") as f:
           data = f.read().strip()
           if not data:
               return {}
           return json.loads(data)
   except:
       return {}


def save_profiles(profiles):
   with open(PROFILE_FILE, "w", encoding="utf-8") as f:
       json.dump(profiles, f, ensure_ascii=False, indent=4)

def get_or_create_profile(name):
   profiles = load_profiles()
   if name not in profiles:
       profiles[name] = {"score": 0}
       save_profiles(profiles)
   return profiles[name]

def update_profile_score(name, score):
   profiles = load_profiles()
   if name not in profiles:
       profiles[name] = {"score": score}
   else:
       profiles[name]["score"] = max(profiles[name]["score"], score)
   save_profiles(profiles)

pygame.init()


class GameMenu:
   def __init__(self):
       self.running = True
       self.label3 = pygame.font.Font('EdgeDisplay-Bold.otf', 40)
       self.start = self.label3.render(f"Start", False, "black")
       self.start_rect = self.start.get_rect(topleft=(600, 360))

   def run(self):
       pygame.init()
       screen = pygame.display.set_mode((1280, 720))
       pygame.display.set_caption("Game Menu")

       while self.running:
           for event in pygame.event.get():
               if event.type == pygame.QUIT:
                   self.running = False
               if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                   mouse = pygame.mouse.get_pos()
                   if self.start_rect.collidepoint(mouse) and pygame.mouse.get_pressed()[0]:
                       self.running = False

           screen.blit(pygame.transform.scale(
               pygame.image.load("Sky_pale.png").convert(), (1280, 720)), (0, 0))

           screen.blit(self.start, self.start_rect)
           pygame.display.flip()

       pygame.quit()

def input_player_name():
   pygame.init()

   screen = pygame.display.set_mode((1280, 720))

   pygame.display.set_caption("Введите имя")

   font = pygame.font.Font(None, 50)
   name = ""

   active = True
   while active:
       for event in pygame.event.get():
           if event.type == pygame.QUIT:
               pygame.quit()
               exit()

           if event.type == pygame.KEYDOWN:
               if event.key == pygame.K_RETURN and len(name) > 0:
                   active = False
               elif event.key == pygame.K_BACKSPACE:
                   name = name[:-1]
               else:
                   if len(name) < 12:
                       name += event.unicode

       screen.blit(pygame.transform.scale(
           pygame.image.load("Sky_pale.png").convert(), (1280, 720)), (0, 0))
       txt = font.render("Введите имя:", True, (0, 0, 0))
       nm = font.render(name, True, (0, 0, 0))

       screen.blit(txt, (20, 40))
       screen.blit(nm, (20, 100))

       pygame.display.flip()

   return name


player_name = input_player_name()
player_profile = get_or_create_profile(player_name)


menu = GameMenu()
menu.run()

pygame.init()
screen = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("IgorStrike")
icon = pygame.image.load('player.png')
pygame.display.set_icon(icon)

# -----------------------------
#        BACKGROUND
# -----------------------------
bg = pygame.transform.scale(pygame.image.load("War3.png").convert(), (1280, 720))
bg_width = bg.get_width()

bg_x1 = 0
bg_x2 = bg_width
bg_scroll_speed = 0.2

lose_bg = pygame.image.load("Sky_pale.png").convert()

# -----------------------------
#      PLAYER SPRITES
# -----------------------------
player1 = pygame.image.load('sold1.png').convert_alpha()
player1_scaled = pygame.transform.scale(player1, (62, 134))
player2_scaled = pygame.transform.scale(pygame.image.load('sold2.png').convert_alpha(), (64, 134))
player3_scaled = pygame.transform.scale(pygame.image.load('sold3.png').convert_alpha(), (70, 132))
player4_scaled = pygame.transform.scale(pygame.image.load('sold4.png').convert_alpha(), (70, 134))
player5_scaled = pygame.transform.scale(pygame.image.load('sold5.png').convert_alpha(), (68, 136))
player6_scaled = pygame.transform.scale(pygame.image.load('sold6.png').convert_alpha(), (70, 132))

shot1_scaled = pygame.transform.scale(pygame.image.load('shot1.png').convert_alpha(), (96, 128))
shot2_scaled = pygame.transform.scale(pygame.image.load('shot2.png').convert_alpha(), (106, 128))
shot3_scaled = pygame.transform.scale(pygame.image.load('shot3.png').convert_alpha(), (124, 128))
shot4_scaled = pygame.transform.scale(pygame.image.load('shot4.png').convert_alpha(), (96, 128))

stand_sprite = [
   pygame.transform.scale(pygame.image.load('stand1.png').convert_alpha(), (92, 134)),
   pygame.transform.scale(pygame.image.load('stand2.png').convert_alpha(), (92, 134)),
   pygame.transform.scale(pygame.image.load('stand3.png').convert_alpha(), (92, 134)),
   pygame.transform.scale(pygame.image.load('stand4.png').convert_alpha(), (92, 134)),
   pygame.transform.scale(pygame.image.load('stand5.png').convert_alpha(), (92, 134)),
   pygame.transform.scale(pygame.image.load('stand6.png').convert_alpha(), (92, 134)),
   pygame.transform.scale(pygame.image.load('stand7.png').convert_alpha(), (92, 134)),
]

playersprite = [player1_scaled, player2_scaled, player3_scaled, player4_scaled, player5_scaled, player6_scaled]
shot_sprite = [shot1_scaled, shot2_scaled, shot3_scaled, shot4_scaled]

# -----------------------------
#      ENEMY SPRITES
# -----------------------------
wild_sprite = [
   pygame.transform.flip(pygame.transform.scale(pygame.image.load("wild_walk1.png"), (102, 72)), True, False),
   pygame.transform.flip(pygame.transform.scale(pygame.image.load("wild_walk2.png"), (108, 60)), True, False),
   pygame.transform.flip(pygame.transform.scale(pygame.image.load("wild_walk3.png"), (126, 52)), True, False),
   pygame.transform.flip(pygame.transform.scale(pygame.image.load("wild_walk4.png"), (110, 50)), True, False),
   pygame.transform.flip(pygame.transform.scale(pygame.image.load("wild_walk5.png"), (116, 64)), True, False),
   pygame.transform.flip(pygame.transform.scale(pygame.image.load("wild_walk6.png"), (102, 68)), True, False),
   pygame.transform.flip(pygame.transform.scale(pygame.image.load("wild_walk7.png"), (108, 62)), True, False),
   pygame.transform.flip(pygame.transform.scale(pygame.image.load("wild_walk8.png"), (126, 50)), True, False),
   pygame.transform.flip(pygame.transform.scale(pygame.image.load("wild_walk9.png"), (110, 52)), True, False),
   pygame.transform.flip(pygame.transform.scale(pygame.image.load("wild_walk10.png"), (114, 64)), True, False),
]

wild_jump_sprite = [pygame.transform.flip(pygame.transform.scale(pygame.image.load("wild_jump1.png"), (100, 44)), True, False),
                   pygame.transform.flip(pygame.transform.scale(pygame.image.load("wild_jump2.png"), (100, 44)), True, False),
                   pygame.transform.flip(pygame.transform.scale(pygame.image.load("wild_jump3.png"), (90, 74)), True, False),
                   pygame.transform.flip(pygame.transform.scale(pygame.image.load("wild_jump4.png"), (86, 76)), True, False),
                   pygame.transform.flip(pygame.transform.scale(pygame.image.load("wild_jump5.png"), (112, 60)), True, False),
                   pygame.transform.flip(pygame.transform.scale(pygame.image.load("wild_jump6.png"), (94, 52)), True, False),
]

woman_sprite = [
pygame.transform.flip(pygame.transform.scale(pygame.image.load("woman_walk1.png"), (78, 126)), True, False),
   pygame.transform.flip(pygame.transform.scale(pygame.image.load("woman_walk2.png"), (78, 126)), True, False),
   pygame.transform.flip(pygame.transform.scale(pygame.image.load("woman_walk3.png"), (76, 124)), True, False),
   pygame.transform.flip(pygame.transform.scale(pygame.image.load("woman_walk4.png"), (68, 122)), True, False),
   pygame.transform.flip(pygame.transform.scale(pygame.image.load("woman_walk5.png"), (68, 126)), True, False),
   pygame.transform.flip(pygame.transform.scale(pygame.image.load("woman_walk6.png"), (68, 122)), True, False),
   pygame.transform.flip(pygame.transform.scale(pygame.image.load("woman_walk7.png"), (72, 122)), True, False),
]

# TODO - тут были вырезанные куски, добавь свои die спрайты
wild_die1 = wild_sprite[0]
wild_die2 = wild_sprite[1]

# -----------------------------
# MAN ENEMY
# -----------------------------
man_sprite = [
   pygame.transform.flip(pygame.transform.scale(pygame.image.load(f"man_walk{i}.png").convert_alpha(),
                                                (58 if i in [1, 5] else 46 if i in [2, 7] else 54, 128)), True, False)
   for i in range(1, 9)
]

player_speed = 0.1
player_x = 200
player_y = 550

current_frame = 0
current_frame_stand = 0
current_frame_shot = 0
current_frame_wild = 0
current_frame_man = 0
current_frame_woman = 0
current_frame_wild_jump = 0

last_time = pygame.time.get_ticks()
last_time_w = pygame.time.get_ticks()
last_time_man = pygame.time.get_ticks()
last_time_woman = pygame.time.get_ticks()
last_time_wild_jump = pygame.time.get_ticks()

enemy_timer = pygame.USEREVENT + 1
pygame.time.set_timer(enemy_timer, 3000)

enemy_list = []
man_enemy_list = []
woman_enemy_list = []

label = pygame.font.Font('EdgeDisplay-Bold.otf', 40)
counter = label.render(f"Frags: 0", False, (0, 0, 0))
miss = label.render(f"Miss: 0", False, (0, 0, 0))
lose_label = label.render("You lose!", False, (0, 0, 0))
restart_label = label.render("Try again", False, (0, 0, 0))
restart_label_rect = restart_label.get_rect(topleft=(600, 300))

c = 0
k = 0

bullet_img = pygame.transform.scale(pygame.image.load('bullets2.png').convert_alpha(), (40, 40))
bullets = []

storona = "r"

gameplay = True

running = True
while running:

   # -----------------------------
   #       BACKGROUND SCROLL
   # -----------------------------
   keys = pygame.key.get_pressed()

   if keys[pygame.K_LEFT]:
       bg_x1 += bg_scroll_speed
       bg_x2 += bg_scroll_speed

   if keys[pygame.K_RIGHT]:
       bg_x1 -= bg_scroll_speed
       bg_x2 -= bg_scroll_speed

   # wrap around
   if bg_x1 <= -bg_width:
       bg_x1 = bg_x2 + bg_width
   if bg_x2 <= -bg_width:
       bg_x2 = bg_x1 + bg_width
   if bg_x1 >= bg_width:
       bg_x1 = bg_x2 - bg_width
   if bg_x2 >= bg_width:
       bg_x2 = bg_x1 - bg_width

   screen.blit(bg, (bg_x1, 0))
   screen.blit(bg, (bg_x2, 0))

   screen.blit(counter, (12, 12))
   screen.blit(miss, (1130, 12))
   screen.blit(label.render(f"Player: {player_name}", False, (0, 0, 0)), (12, 60))
   screen.blit(label.render(f"Best: {player_profile['score']}", False, (0, 0, 0)), (12, 100))

   # -----------------------------
   #        GAMEPLAY
   # -----------------------------
   if gameplay:
       player_rect = player1_scaled.get_rect(topleft=(player_x, player_y))

       # -----------------------------
       # ENEMY - MAN
       # -----------------------------
       for i, el in enumerate(list(man_enemy_list)):
           if pygame.time.get_ticks() - last_time_man > 100:
               current_frame_man = (current_frame_man + 1) % len(man_sprite)
               el.x -= 10
               last_time_man = pygame.time.get_ticks()

           screen.blit(man_sprite[current_frame_man], (el.x, el.y))

           if el.x < -20:
               man_enemy_list.pop(i)

           if player_rect.colliderect(el):
               man_enemy_list.clear()
               gameplay = False
               break

       # -----------------------------
       # ENEMY - WILD
       # -----------------------------
       for i, el in enumerate(list(enemy_list)):
           if pygame.time.get_ticks() - last_time_w > 100:
               current_frame_wild = (current_frame_wild + 1) % len(wild_sprite)
               current_frame_wild_jump = (current_frame_wild_jump + 1) % len(wild_jump_sprite)
               el.x -= 10
               last_time_w = pygame.time.get_ticks()
           if abs(player_x - el.x) > 500:
               screen.blit(wild_sprite[current_frame_wild], (el.x, el.y))
           else:

               screen.blit(wild_jump_sprite[current_frame_wild_jump], (el.x, el.y))


           if el.x < -20:
               enemy_list.pop(i)

           if player_rect.colliderect(el):
               enemy_list.clear()
               gameplay = False
               break

       # -----------------------------
       # ENEMY - WOMAN
       # -----------------------------

       for i, el in enumerate(list(woman_enemy_list)):
           if pygame.time.get_ticks() - last_time_woman > 100:
               current_frame_woman = (current_frame_woman + 1) % len(woman_sprite)
               el.x -= 10
               last_time_woman = pygame.time.get_ticks()

           screen.blit(woman_sprite[current_frame_woman], (el.x, el.y))

           if el.x < -20:
               enemy_list.pop(i)

           if player_rect.colliderect(el):
               woman_enemy_list.clear()
               gameplay = False
               break


       # -----------------------------
       # PLAYER MOVEMENT
       # -----------------------------
       if keys[pygame.K_LEFT]:
           player_x -= player_speed
           if pygame.time.get_ticks() - last_time > 100:
               current_frame = (current_frame + 1) % len(playersprite)
               last_time = pygame.time.get_ticks()

           screen.blit(pygame.transform.flip(playersprite[current_frame], True, False), (player_x, player_y))
           storona = "l"

       elif keys[pygame.K_RIGHT]:
           player_x += player_speed
           if pygame.time.get_ticks() - last_time > 100:
               current_frame = (current_frame + 1) % len(playersprite)
               last_time = pygame.time.get_ticks()

           screen.blit(playersprite[current_frame], (player_x, player_y))
           storona = "r"

       elif keys[pygame.K_UP]:
           if player_y > 474:
               player_y -= player_speed

           if pygame.time.get_ticks() - last_time > 100:
               current_frame = (current_frame + 1) % len(playersprite)
               last_time = pygame.time.get_ticks()

           screen.blit(playersprite[current_frame], (player_x, player_y))

       elif keys[pygame.K_DOWN]:
           if player_y < 590:
               player_y += player_speed

           if pygame.time.get_ticks() - last_time > 100:
               current_frame = (current_frame + 1) % len(playersprite)
               last_time = pygame.time.get_ticks()

           screen.blit(playersprite[current_frame], (player_x, player_y))

       elif keys[pygame.K_SPACE]:

           if pygame.time.get_ticks() - last_time > 100:
               current_frame_shot = (current_frame_shot + 1) % len(shot_sprite)
               last_time = pygame.time.get_ticks()

               if current_frame_shot == 2:
                   if storona == "r":
                       bullets.append({"rect" : bullet_img.get_rect(topleft=(player_x + 80, player_y + 35)), "dir" : 1})
                   else:
                       bullets.append({"rect" : bullet_img.get_rect(topleft=(player_x - 80, player_y + 35)), "dir" : -1})
           if storona == "r":
               screen.blit(shot_sprite[current_frame_shot], (player_x, player_y))
           else:
               screen.blit(pygame.transform.flip(shot_sprite[current_frame_shot], True, False), (player_x, player_y))

       else:
           if pygame.time.get_ticks() - last_time > 100:
               current_frame_stand = (current_frame_stand + 1) % len(stand_sprite)
               last_time = pygame.time.get_ticks()

           if storona == "r":
               screen.blit(stand_sprite[current_frame_stand], (player_x, player_y))
           else:
               screen.blit(pygame.transform.flip(stand_sprite[current_frame_stand], True, False), (player_x, player_y))

       # -----------------------------
       # BULLETS
       # -----------------------------
       new_bullets = []

       for b in bullets:
           rect = b["rect"]
           direction = b["dir"]


           rect.x += 2 * direction
           hit = False  # была ли пуля удалена

           # вылетела за экран
           if rect.x < -50 or rect.x > 1300:
               k += 1
               miss = label.render(f"Miss: {k}", False, (0, 0, 0))
               continue  # не добавляем пулю в новый список

           # попадание в wild врага
           for idx, en in enumerate(list(enemy_list)):
               if rect.colliderect(en):
                   c += 1
                   counter = label.render(f"Frags: {c}", False, (0, 0, 0))
                   enemy_list.pop(idx)
                   if c > player_profile['score']:
                       player_profile['score'] = c
                       update_profile_score(player_name, c)
                   hit = True
                   break

           # попадание в man врага
           if not hit:
               for idx, en in enumerate(list(man_enemy_list)):
                   if rect.colliderect(en):
                       c += 1
                       counter = label.render(f"Frags: {c}", False, (0, 0, 0))
                       man_enemy_list.pop(idx)
                       if c > player_profile['score']:
                           player_profile['score'] = c
                           update_profile_score(player_name, c)
                       hit = True
                       break

           # попадание в woman врага
           if not hit:
               for idx, en in enumerate(list(woman_enemy_list)):
                   if rect.colliderect(en):
                       c += 1
                       counter = label.render(f"Frags: {c}", False, (0, 0, 0))
                       woman_enemy_list.pop(idx)
                       if c > player_profile['score']:
                           player_profile['score'] = c
                           update_profile_score(player_name, c)
                       hit = True
                       break

           if not hit:
               screen.blit(bullet_img, rect.topleft)
               new_bullets.append(b)

       # заменяем список пуль
       bullets = new_bullets


   else:
       screen.blit(lose_bg, (0, 0))
       screen.blit(lose_label, (600, 360))
       update_profile_score(player_name, c)
       screen.blit(restart_label, restart_label_rect)

       mouse = pygame.mouse.get_pos()
       if restart_label_rect.collidepoint(mouse) and pygame.mouse.get_pressed()[0]:
           gameplay = True
           player_x = 300
           enemy_list.clear()
           man_enemy_list.clear()
           bullets.clear()
           c = 0
           k = 0
           counter = label.render(f"Frags: 0", False, (0, 0, 0))
           miss = label.render(f"Miss: 0", False, (0, 0, 0))

   pygame.display.update()

   for event in pygame.event.get():
       if event.type == pygame.QUIT:
           running = False
           pygame.quit()

       if event.type == enemy_timer:
           num = random.randint(1, 3)
           if num == 1:
               enemy_list.append(
                   wild_sprite[current_frame_wild].get_rect(
                       topleft=(player_x + 1300, random.randint(550, 650))
                   )
               )
           elif num == 2:
               man_enemy_list.append(
                   man_sprite[current_frame_man].get_rect(
                       topleft=(player_x + 1300, random.randint(550, 600))
                   )
               )
           elif num == 3:
               woman_enemy_list.append(
                   man_sprite[current_frame_man].get_rect(
                       topleft=(player_x + 1300, random.randint(550, 600))
                   )
               )
