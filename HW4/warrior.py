"""модуль для объявления классов"""

class Warrior:
    counter = 0

    def __init__(self, health = 50, attack = 5):
        Warrior.counter += 1
        self.health = health
        self.attack = attack

    def discribe(self):   # описание воина
        print(f"Type: {self.__class__.__name__}, Health {self.health}, Attack {self.attack}")

    def add(self, value):
        self.health += value
        self.attack += value
        return self

    def mul(self, value):
            self.health *= value
            self.attack *= value
            return self
    
    @property
    def is_alive(self):
        if self.health > 0:
            return True
        else:
            return False 

class Elf(Warrior):
    counter = 0
    def __init__(self, health = 45, attack = 7, agility = 3):
        super().__init__(health, attack)
        self.agility = agility  # уклоненние каждый agility + 1 удар

    def damage(self):
        return self.attack 

    def defense(self, value_damage):
        Elf.counter += 1
        if Elf.counter % (self.agility + 1) == 0:
            value_damage = 0
            self.health -= value_damage
            #return(self.health)
        else:
            self.health -= value_damage
            #return self.health

class Ork(Warrior):
    counter = 0

    def __init__(self, health = 55, attack = 6, fury = 2):
        super().__init__(health, attack)
        self.fury = fury  # урон на attack + fury  каждый 3 удар  

    def damage(self):
        Ork.counter +=1
        if Ork.counter % 3 == 0:
            return(self.attack + self.fury)
        else:
            return self.attack
        
    def defense(self, value_damage):
        self.health -= value_damage    
        #return self.health
    
class Dragon(Warrior):
    
    def __init__(self, health = 100, attack = 10, fire_damage = 4):
        super().__init__(health, attack)
        self.fire_damage = fire_damage  # урон на attack + fire_damage  1 противнику, след.противник получает только fire_damage 

    def damage(self):
        return(self.attack + self.fire_damage)

    def damage_fire(self):
            return(self.fire_damage)
        
    def defense(self, value_damage):
        self.health -= value_damage    
        #return self.health

class Hobbit(Warrior):
    counter = 0

    def __init__(self, health = 35, attack = 3, stealth = 4):
        super().__init__(health, attack)
        self.stealth = stealth  # каждый stealth удар удваивает урон
    
    def damage(self):
        Hobbit.counter +=1
        if Hobbit.counter % self.stealth == 0:
            return(self.attack * 2)
        else:
            return self.attack
                
    def defense(self, value_damage):
        self.health -= value_damage    
        #return self.health


class Dwarf(Warrior):
    
    def __init__(self, health = 60, attack = 4, defenses = 5):
        super().__init__(health, attack)
        self.defenses = defenses  # уменьшает входящий урон на defense 

    def damage(self):
        return self.attack 
    
    def defense(self, value_damage):
        value_damage -= self.defenses
        if value_damage < 0:
            value_damage = 0
        self.health -= value_damage
        #return(self.health)
        
def figth(obj1, obj2):  # битва двух воинов
    curent_obj = obj1
    waiting_obj = obj2
    counter_figth = 0

    n = max(obj1.health, obj2.health)
    for step in range(n):
        while curent_obj.is_alive:
            counter_figth += 1
            waiting_obj.defense(curent_obj.damage())
            #print(f"obj1 {curent_obj.health} {curent_obj.is_alive}")
            #curent_obj.discribe()     # можно посмотреть ход битвы
            curent_obj, waiting_obj = waiting_obj, curent_obj

    if counter_figth % 2 == 0:
        return False
    else:
        return True

class Army:
    def __init__(self):
        self.members = []

    @property
    def is_alive(self):
        for member in self.members:
            if member.is_alive:
                return True
            else:
                return False 

    def add_members(self, warriortype, count):
        for member in range(count):
            self.members.append(warriortype)

    def info(self):
        print(self.members)

class Battle:  # функция figth_army не закончена!
    def figth_army(self, army1, army2):
        if army1.is_alive == False and army2.is_alive == False:
            print("Battle не состоится. Нет армий")
        elif army1.is_alive and army2.is_alive == False:
            print(True)
        elif army1.is_alive == False and army2.is_alive:
            print(False)     
        else:
            war1 = army1.members[0]
            war2 = army2.members[0]
        
            flag = figth(war1,war2)
            if flag:
                current_w = war1
            else:
                current_w = war2

            print(flag)  
            print(current_w)
