from Star import Star
from Goomba import Goomba
from Ground import Ground
from GoombaWalk import Goombawalk
from GoombaAdv import GoombaAdv
import subprocess
import os
import time
from BlinkingRobot import BlinkingRobot

star = Star(0)
goomba = Goomba(4) #Goomba has speed of 4
ground = Ground(120)
goomba_adv = GoombaAdv(4) #GoombaAdv with speed of 4
blink_robot = BlinkingRobot(2)

# for i in range(3):
#     subprocess.run('cls' if os.name == 'nt' else 'clear', shell=True) # Clear console using subprocess
#     goomba.draw_sprite()
#     goomba.update_pos()
#     time.sleep(0.3) # wait 0.3 seconds

# goomba.change_dir()
# goomba.update_pos()

# for i in range(3):
#     subprocess.run('cls' if os.name == 'nt' else 'clear', shell=True) # Clear console using subprocess
#     goomba.draw_sprite()
#     goomba.update_pos()
#     time.sleep(0.3) # wait 0.3 seconds

# gWalkAnimation = Goombawalk(star, goomba_adv, ground)
gWalkAnimation = BlinkingRobot(blink_robot)

#Clear console using subprocess
subprocess.run('cls' if os.name == 'nt' else 'clear', shell=True)

#run
gWalkAnimation.start_animation()
