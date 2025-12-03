from entity.grass import Grass
from entity.rock import Rock
from map import Map
from simulation import Simulation
map = Map(10,10)
simulation = Simulation(map)
simulation.start_simulation()