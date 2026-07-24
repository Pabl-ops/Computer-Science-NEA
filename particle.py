import math

drag_coef = 0.25 
density_air = 1.225
drag_k = drag_coef*density_air*0.5 #Calculates a drag constant

class Particle:
    def __init__(self, velocityX, velocityY, mass): # Initialising the particle class
        
         #Puts x and y velocities in a vector format where velocity = [vx,vy]
        self.velocity =[velocityX, velocityY]  

        self.acceleration = [0,0]
        self.force = [0,0]
        
        self.radius = 2 # meters
        self.mass = mass
        self.position = [100,100]

    def applyGravity(self, gravity):
        #Multiplies gravity by mass to get the force of gravity and adds to vertical vector
        self.force[1] += gravity[1]*self.mass
    
    def applyAirResistance(self, constant): #takes in constant to calculate drag
        #calculates the magnitude of the velocity and rounds it
        velocityMagnitude = round(math.sqrt(self.velocity[0]**2 + self.velocity[1]**2),4)
        #Calculating the resultant drag force
        drag = constant * velocityMagnitude * self.radius*math.pi

        self.force[0] -= (self.velocity[0] / velocityMagnitude) * drag # Calculates unit vector & calculates drag horizontally
        self.force[1] -= (self.velocity[1] / velocityMagnitude) * drag # Calculates unit vector & calculates drag vertically

    def update(self, dt):
        pass

    def draw(self, screen):
        pass

    def resetForces(self):
        self.force = [0,0]

particle = Particle(5,4,26)
drag_coef = 0.25 
density_air = 1.225
drag_k = drag_coef * density_air #Calculates a drag constant

print(particle.applyAirResistance(drag_k))
