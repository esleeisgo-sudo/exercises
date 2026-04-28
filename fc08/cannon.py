import time


class Cannon:
    def __init__(self, name, hp, ammo, power, fps):
        self.name = name
        self.hp = hp
        self.ammo = ammo
        self.power = power
        self.fps = fps
        self.print_status()

    def print_status(self):
        print(f'{self.name}: hp={self.hp} ammo={self.ammo}')

    def is_alive(self):
        return self.hp > 0

    def fire(self, target):
        if self.ammo > 0:
            print(f'{self.name}: boom! -> {target.name}')
            self.ammo -= 1
            target.hp -= self.power
            if target.hp <= 0:
                print(f'{target.name} is terminated.')
                target.hp = 0
        else:
            print(f'{self.name}: out of ammo')

    def fire_for_a_sec(self):
        delay = 1 / self.fps
        for _ in range(self.fps):
            if self.ammo > 0:
                print(f'{self.name}: boom!')
                self.ammo -= 1
                time.sleep(delay)
            else:
                print('out of ammo')
                print('ammo left:', self.ammo)
                break


if __name__ == '__main__':
    prof = Cannon('yj', 100, 5, 25, 6)
    ta = Cannon('km', 200, 10, 5, 3)
    prof.fire(ta)
    prof.print_status()
    ta.print_status()
    prof.fire_for_a_sec()