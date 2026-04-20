import time

class Cannon:
    def __init__(self,name,hp,ammo,power,fps):
        self.name=name
        self.hp=hp
        self.ammo=ammo
        self.power=power
        self.fps=fps
        self.print_status()

    def print_status(self):
        print(f'{self.name} HP:{self.hp} Ammo:{self.ammo} Power:{self.power} FPS:{self.fps}')

    def fire(self,target):
        if self.ammo>0:
            print(f'{self.name}: boom! -> {target.name}')
            self.ammo-=1
            target.hp-=self.power
            if target.hp<=0:
                print(f'{target.name} is terminated.')
                target.hp=0
        else:
            print(f'{self.name} out of ammo!')

prof=Cannon('ys',100,5,25,6)
ta=Cannon('es',200,10,5,3)
prof.fire(ta)
prof.print_status()
ta.print_status()