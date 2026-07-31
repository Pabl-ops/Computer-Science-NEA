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


    def update(self, dt):
        pass

    def draw(self, screen):
        pass



particle = Particle(5,4,26)
drag_coef = 0.25 
density_air = 1.225
drag_k = drag_coef * density_air #Calculates a drag constant

print(particle.applyAirResistance(drag_k))
