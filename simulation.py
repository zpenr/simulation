from entity.entity import Entity
from entity.rock import Rock
from entity.grass import Grass
from entity.tree import Tree
from entity.creature.predator import Predator
from entity.creature.herbivore import Herbivore
import time
import random

class Simulation():
    def __init__(self, map, number_of_rocks=4, number_of_grass=4, number_of_trees=4, number_of_predators = 2, number_of_herbivore = 2, predators_hp = 100, predators_speed = 2, predators_strenght = 10, herbivore_hp = 100, herbivore_speed = 2):
        self.map = map
        self.number_of_rocks = number_of_rocks
        self.number_of_grass = number_of_grass
        self.number_of_trees = number_of_trees
        self.number_of_predators = number_of_predators
        self.number_of_herbivore = number_of_herbivore
        self.predators_hp = predators_hp
        self.predators_speed = predators_speed
        self.predators_strenght = predators_strenght
        self.herbivore_hp = herbivore_hp
        self.herbivore_speed = herbivore_speed
        self.grass_coords = []
        self.predators = []
        self.herbivores_coords = []
        self.herbivores_list = []
        self.predators_list = []

    def _generate_position_to_entity(self):
        x = random.randint(0,self.map.width-1)
        y = random.randint(0,self.map.high-1)
        while self.map.terroty[y][x].type() != "Void":
            x = random.randint(0,self.map.width-1)
            y = random.randint(0,self.map.high-1)
        return x,y

    def _place_entitys(self, entity, number_of_entity):
        for _ in range(number_of_entity):
            x,y = self._generate_position_to_entity()
            self.map.terroty[y][x] = entity([y,x])
            
    
    def _place_predators(self):
        for _ in range(self.number_of_predators):
            x,y = self._generate_position_to_entity()
            self.map.terroty[y][x] = Predator(position = [x,y], hp = self.predators_hp, max_hp = self.predators_hp, speed = self.predators_speed, strenght = self.predators_strenght)        
            self.predators_list.append(self.map.terroty[y][x])

    def _place_herbivores(self):
        for _ in range(self.number_of_herbivore):
            x,y = self._generate_position_to_entity()
            self.map.terroty[y][x] = Herbivore(position = [x,y], hp = self.herbivore_hp, max_hp = self.herbivore_hp, speed = self.herbivore_speed)
            self.herbivores_list.append(self.map.terroty[y][x])

    def _update_coords(self):

        self.grass_coords = []
        self.herbivores_coords = []
        
        for y in range(self.map.high):
            for x in range(self.map.width):
                entity = self.map.terroty[y][x]
                if entity.type() == 'Grass':
                    self.grass_coords.append((y, x))
                elif entity.type() == 'Herbivore':
                    self.herbivores_coords.append((y, x))

    def init_action(self):
        self.map.generate_void_map()
        self._place_entitys(Rock, self.number_of_rocks)
        self._place_entitys(Tree, self.number_of_trees)
        self._place_entitys(Grass, self.number_of_grass)
        self._place_predators()
        self._place_herbivores()
        self.simulation = True

    def next_turn(self):
        self._update_coords()

        for herbivore in self.herbivores_list:
            
            if self.grass_coords:

                if (herbivore.position[1], herbivore.position[0]) in self.grass_coords:
                    herbivore.eat_grass(self.map.terroty[herbivore.position[1]][herbivore.position[0]],self.map)
                    self.grass_coords.remove((herbivore.position[1], herbivore.position[0]))
                    
                else:
                    print(herbivore.position)
                    herbivore.make_move(self.map, self.grass_coords)


        for predator in self.predators_list:
            # herbivore = None
            if len(self.herbivores_list)!=0:
                
                predator.make_move(self.map, [(h.position[1], h.position[0]) for h in self.herbivores_list])
                x,y = predator.position
                neighbor_coords = [(y-1,x),(y,x-1),(y+1,x),(y,x+1)]

                for nigb_x, nigb_y in neighbor_coords:
                    if 0 <= nigb_y < self.map.high and 0 <= nigb_x < self.map.width:
                        if self.map.terroty[nigb_y][nigb_x].type() == 'Herbivore':
                            herbivore = self.map.terroty[nigb_y][nigb_x]
                            predator.bite(herbivore)
                            if herbivore.is_kill():
                                herbivore.kill(self.map)
                                if herbivore in self.herbivores_list:
                                    self.herbivores_list.remove(herbivore)
                            break
                
    def restoration_grass(self):
        self._place_entitys(Grass, self.number_of_grass - len(self.grass_coords))

    def render_map(self):
        emojies_to_entitys = {'Void': '  ','Tree' : '🌳', 'Grass': '🌿', 'Rock': '🪨', 'Predator': '🦖', 'Herbivore':'🦓' }
        print("\n============================================================================\n")
        for y in range(self.map.high):
            entitys = []
            for x in range(self.map.width):
                entitys.append(emojies_to_entitys[self.map.terroty[y][x].type()])
                # if self.map.terroty[y][x].type() == 'Grass':
                # if self.map.terroty[y][x].type() == 'Herbivore':
                #     print(self.map.terroty[y][x].hp)
            print(*entitys)

    def start_simulation(self):
        self.init_action()
        self.render_map()
        while self.simulation:
            time.sleep(2)
            self.next_turn()
            self.restoration_grass()
            self.render_map()
            