import matplotlib.pyplot as plt
import numpy as np
import statistics
import matplotlib.patches as patches

import matplotlib
matplotlib.use('TKAgg') # use this backend

# constants of pv=nrt

no_of_particles=100            # moles
temperture=10                 # in k
r=8.314
volume_of_container=100
speed=2.5
time=1000
collisions=[0]*no_of_particles
radius=25

x=np.random.uniform(-1,1,size=(no_of_particles,2))
m=np.sqrt(np.square(x[0])+np.square(x[1]))
x[0]=x[0]/m
x[1]=[1]/m

initial_position=np.random.rand(no_of_particles,2)*volume_of_container
direction=x


fig,ax=plt.subplots()
scatter=ax.scatter(initial_position[:,0],initial_position[:,1],marker='o',s=6)
ax.set_xlim(0,volume_of_container)
ax.set_ylim(0,volume_of_container)


plt.gca().set_aspect('equal',adjustable='box')




for steps in range(time):
    for i in range(no_of_particles):
        for j in range(2):
            if(initial_position[i,j]<0):
                direction[i,j]*=-1
                collisions[i]+=1
                xp,yp=initial_position[i]
                if(xp<0):
                    initial_position[i][0]=-xp
                if(yp<0):
                    initial_position[i][1]=-yp

                
            if(initial_position[i,j]>volume_of_container):
                direction[i,j]*=-1
                collisions[i]+=1

                xp,yp=initial_position[i]

                if(xp>volume_of_container):
                        initial_position[i][0]=initial_position[i][0]-(xp-volume_of_container)
                if(yp>volume_of_container):
                        initial_position[i][1]=initial_position[i][1]-(yp-volume_of_container)


    scatter.set_offsets(initial_position)
    initial_position+=direction

    if not plt.fignum_exists(fig.number):
        break

    x=np.random.uniform(-1,1,size=(no_of_particles,2))
    m=np.sqrt(np.square(x[0])+np.square(x[1]))
    x[0]=x[0]/m
    x[1]=[1]/m

    direction=x*speed
    plt.pause(0.001)

plt.show()






print(f'max no of collisions ={max(collisions)}')
print(f'total no of collisions={sum(collisions)}')
print(f'average no of collisions per particle={statistics.mean(collisions)}')
print(f'average no of collisions per second={sum(collisions)/time}')



















    
