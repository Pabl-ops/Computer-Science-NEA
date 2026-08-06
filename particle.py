import math
import time

drag_coef = 0.25 
density_air = 1.225
drag_k = drag_coef*density_air*0.5 #Calculates a drag constant

class Particle:
    def __init__(self, velocityX, velocityY, mass): # Initialising the particle class
        
         #Puts x and y velocities in a vector format where velocity = [vx,vy]
        self.velocity =[velocityX, velocityY]  

        self.acceleration = [0,0]
        self.force = [0,0]
        
        self.radius = 0.5 # meters
        self.mass = mass
        self.position = [0,0]

    def applyGravity(self, gravity):
        #Multiplies gravity by mass to get the force of gravity and adds to vertical vector
        self.force[1] -= round(gravity*self.mass,5)
        return self.force[1]
    
    def applyAirResistance(self, constant): #takes in constant to calculate drag
        #calculates the magnitude of the velocity and rounds it
        velocityMagnitude = round(math.sqrt(self.velocity[0]**2 + self.velocity[1]**2),4)
        #Calculating the resultant drag force
        drag = constant * (velocityMagnitude**2) * (self.radius**2)*math.pi #used formula for drag to calculate it

        self.force[0] -= round((self.velocity[0] / velocityMagnitude) * drag, 5) # Calculates unit vector & calculates drag horizontally
        self.force[1] -= round((self.velocity[1] / velocityMagnitude) * drag, 5) # Calculates unit vector & calculates drag vertically
        return drag, velocityMagnitude

    def resetForces(self):
        self.force = [0,0]



    def update(self, dt): #calculate new horizontal + vertical components and adds onto existing attribute
        self.acceleration[0] += self.force[0] / self.mass, 
        self.acceleration[1] += self.force[1] / self.mass,

        self.velocity[0] += self.acceleration[0] * dt
        self.velocity[1] += self.acceleration[1] * dt

        self.position[0] += self.velocity[0] * dt
        self.position[1] += self.velocity[1] * dt

    def draw(self, screen):
        pass


particle = Particle(6,12,5)
drag_coef = 0.25
density_air = 1.225
drag_k = drag_coef * density_air * 0.5 #Calculates a drag constant
g = 10
dt = 1
t = 0

while t < 10 :

    print(round(particle.position[0],5), round(particle.position[1],5), 
          round(particle.velocity[0],5), round(particle.velocity[1],5),
          round(particle.acceleration[0],5), round(particle.acceleration[1],5))
    particle.resetForces()
    particle.applyGravity(g)
    particle.applyAirResistance(drag_k)

    particle.update(dt)

    t += 0.5
    time.sleep(1)
