from Goomba import Goomba

class GoombaAdv(Goomba):

    def __init__(self, speed):
        super().__init__(speed)
        self.goombaSpriteLeftFoot = [""] * 10
        self.goombaSpriteRightFoot = [""] * 10
        self.counter = 0
        self._set_sprite()

    def draw_sprite(self):
        # increases every time the frame updates
        self.counter += 1
        
        # modulo used to check counter
        if self.counter % 2 == 1:  # if odd, display left foot
            currentSprite = self.goombaSpriteLeftFoot
        else:  # if even, display right foot
            currentSprite = self.goombaSpriteRightFoot
        
        # make space for the Goomba's position
        spaces = " " * self._Goomba__pos_x
        
        # draw the position 
        for each_line in currentSprite:
            print(spaces + each_line)

    def _set_sprite(self):

        # the sprites left foot movement
        self.goombaSpriteLeftFoot[0] =     r"     ________  "
        self.goombaSpriteLeftFoot[1] =     r"    /        \ "
        self.goombaSpriteLeftFoot[2] =     r"   /  \    /  \ "
        self.goombaSpriteLeftFoot[3] =     r"  /   |    |   \ "
        self.goombaSpriteLeftFoot[4] =     r" /  -^------^-  \ "
        self.goombaSpriteLeftFoot[5] =     r"|________________|"
        self.goombaSpriteLeftFoot[6] =     r" ____ /    \ "  
        self.goombaSpriteLeftFoot[7] =     r"/____\      |____ "
        self.goombaSpriteLeftFoot[8] =     r"       ==== /____\ "
        self.goombaSpriteLeftFoot[9] =     "                     "
        
        
        # the sprites right foot movement 
        self.goombaSpriteRightFoot[0] =    r"     ________  "
        self.goombaSpriteRightFoot[1] =    r"    /        \ "
        self.goombaSpriteRightFoot[2] =    r"   /  \    /  \ "
        self.goombaSpriteRightFoot[3] =    r"  /   |    |   \ "
        self.goombaSpriteRightFoot[4] =    r" /  -^------^-  \ "
        self.goombaSpriteRightFoot[5] =    r"|________________|"
        self.goombaSpriteRightFoot[6] =    r"      /    \ ____ "
        self.goombaSpriteRightFoot[7] =    r" ____|      /____\ "
        self.goombaSpriteRightFoot[8] =    r"/____\ ====         "
        self.goombaSpriteRightFoot[9] =    r"                     "
        