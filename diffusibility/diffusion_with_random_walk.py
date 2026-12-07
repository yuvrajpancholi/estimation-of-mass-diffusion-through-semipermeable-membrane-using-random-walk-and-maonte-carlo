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
time=100000
collisions=[0]*no_of_particles
radius=25
porosity=0.05


x=np.random.uniform(-1,1,size=(no_of_particles,2))
m=np.sqrt(np.square(x[0])+np.square(x[1]))
x[0]=x[0]/m
x[1]=[1]/m



initial_position=np.random.rand(no_of_particles,2)*volume_of_container
x_,y_=2*(initial_position[:,0]-volume_of_container/2)/volume_of_container,2*(initial_position[:,1]-volume_of_container/2)/volume_of_container
initial_position[:,0],initial_position[:,1]=((x_*np.sqrt(1-(np.square(y_)/2)))*radius)+((volume_of_container)/2),((y_*np.sqrt(1-(np.square(x_)/2)))*radius)+((volume_of_container)/2)
direction=x
starting_position=initial_position
time_vector=[0]*no_of_particles
min_time=float('inf')



fig,ax=plt.subplots()
scatter=ax.scatter(initial_position[:,0],initial_position[:,1],marker='o')
ax.set_xlim(0,volume_of_container)
ax.set_ylim(0,volume_of_container)

membrane=patches.Circle((volume_of_container/2,volume_of_container/2),radius=radius,fill=True,facecolor='lightblue',alpha=0.3,edgecolor='red',linestyle='--',linewidth=3)

ax.add_patch(membrane)
plt.gca().set_aspect('equal',adjustable='box')



d_old=[0]*no_of_particles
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

        probablities=np.random.rand(no_of_particles)
        
        
        d_new=np.sqrt(np.square(initial_position[:,0]-(volume_of_container/2))+np.square(initial_position[:,1]-(volume_of_container/2)))
        for l in range(no_of_particles):
            if(d_old[l]<radius and d_new[l]>radius):
                if(probablities[l]>porosity):
                    dx,dy=initial_position[l,0]-volume_of_container/2,initial_position[l,1]-volume_of_container/2
                    distance=np.sqrt(dx**2+dy**2)
                    nx,ny=dx/distance,dy/distance
                    v_perp=np.array([(nx*direction[l,0]+ny*direction[l,1])*nx,(nx*direction[l,0]+ny*direction[l,1])*ny])

                    v_tangential=direction[l]-v_perp

                    direction[l]=v_tangential-v_perp

                    o=distance-radius

                    initial_position[l,0]=(volume_of_container/2)+nx*(radius-o)
                    initial_position[l,1]=(volume_of_container/2)+ny*(radius-o)

                    time_vector[l]=1

            if(d_old[l]>radius and d_new[l]<radius):
                if(probablities[l]>porosity):
                    dx,dy=initial_position[l,0]-volume_of_container/2,initial_position[l,1]-volume_of_container/2
                    distance=np.sqrt(dx**2+dy**2)
                    nx,ny=dx/distance,dy/distance
                    v_perp=np.array([(nx*direction[l,0]+ny*direction[l,1])*nx,(nx*direction[l,0]+ny*direction[l,1])*ny])
                     
                    v_tangential=direction[l]-v_perp
                     
                    direction[l]=v_tangential-v_perp

                    initial_position[l,0]=(volume_of_container/2)+nx*(radius+o)
                    initial_position[l,1]=(volume_of_container/2)+ny*(radius+o)

            if(all(time_vector)==1):
                min_time=min(steps,min_time)         
                      
                    



        d_old=d_new.copy()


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
average_time=min_time/no_of_particles
d_effective=radius**2/(8*average_time)

print(min_time)
print(f'max no of collisions ={max(collisions)}')
print(f'total no of collisions={sum(collisions)}')
print(f'average no of collisions per particle={statistics.mean(collisions)}')
print(f'average no of collisions per second={sum(collisions)/time}')
