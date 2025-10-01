"""
solving ∂T/∂x = αΔT
--> Analytically
--> Numerically --> Using Finited Difference Method, approx derivative

Tylore's Series, approx function with its derivatives

∂T/∂x - αΔT = 0
2D Cartesian form

∂u/∂T - α() = 0

"""
import numpy as np
import matplotlib.pyplot as plt

#In theory continous rod, bu simulate wit discrete rod with nodes
#Characteristics of rod: Length and diffusivity

a = 111 #Thermal diffusivity of copper (mm^2/s)
length = 50 # mm
time = 4 # seconds

nodes = 10


#Discrete elements: Spatial (Δx - between two consecutive node), Temporal (Δt - time interval in the simulation)

#CHOOSING Δx and Δt
# Smaller Δx, better precision
# For stability Δt has to be chosen carefully, were
# Δt <= 0.5 * (Δx)^2 / α
# Comes form the sability analysus of the finited difference scheme
# Without it the system can diverge 

dx = length / nodes
dt = 0.5 * (dx)**2 / a

#Initialise rod, Temperatures of boundary nodes
t_nodes = int(time/dt)
u = np.zeros(nodes) + 20 #Starting at 20 degrees

u[0] = 100
u[-1] = 100


#Visualisation by plotting

fig, axis = plt.subplots()

pcm = axis.pcolormesh([u], cmap=plt.cm.jet, vmin=0, vmax=100)
plt.colorbar(pcm, ax=axis)
axis.set_ylim([-2, 3])



#Simulation 

counter = 0

while counter < time:
  w = u.copy()
  #Iterate throught every node and computer the differential scheme
  for i in range(1, nodes - 1):
    u[i] = dt * a * (w[i - 1] - 2 * w[i] + w[i + 1]) / dx ** 2 + w[i]

  counter += dt

  print(f"t: {counter}, Average temp: {np.average(u)}")

  #Update plotting
  pcm.set_array([u])
  axis.set_title(f"Distribution at t = {format(counter)}")
  plt.pause(0.01) #Set to 1ms

plt.show()