from Goomba import Goomba
import time
import subprocess
import os

class BlinkingRobot(Goomba):

    def __init__(self, speed: int):
        super().__init__(speed)
        self.robotEyesOpen = [""] * 10
        self.robotEyesClosed = [""] * 10
        self.counter = 1
        self._set_sprite()
        # self.is_open_eyes = True

    def draw_sprite(self):
        # increases every time frame updates
        self.counter += 1
        
        # modulo used to check counter
        if self.counter % 2 == 1:  # if odd, open eyes
            currentSprite = self.robotEyesOpen
        else:  # if even, closed eyes
            currentSprite = self.robotEyesClosed
        
        # make space for the robot's position
        spaces = " " * self._Goomba__pos_x
        
        # draw the position 
        for each_line in currentSprite:
            print(spaces + each_line)
        return super().draw_sprite()

    def _set_sprite(self):
        # the sprite opening its eyes
        self.robotEyesOpen[0] =    r"  [ * * ] "
            
        
        # the sprite closing its eyes 
        self.robotEyesClosed[0] =   r"  [ - - ] "
            

    def start_animation(self):
        frame_number = 20  # number of frames drawn
        sleep_time = 0.5    # time between frames (slower for blinking effect)
        
        for i in range(frame_number):
            subprocess.run('cls' if os.name == 'nt' else 'clear', shell=True)
            self.draw_sprite()
            time.sleep(sleep_time)