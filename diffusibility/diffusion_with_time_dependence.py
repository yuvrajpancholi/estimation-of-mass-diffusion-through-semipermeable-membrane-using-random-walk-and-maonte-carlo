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
molar_mass=0.028 # for nitrogen
volume_of_container=300
speed=2.5
time=5000
scale_factor=0.01
collisions=[0]*no_of_particles
delta_position=np.zeros((no_of_particles,2))
c_xx,c_yy,c_xy=[],[],[]
radius=25
sigma=np.sqrt(r*temperture/molar_mass)*scale_factor
porosity=0.05
d_not=(sigma**2)/(4)



t_membrane=(radius**2)/(2*d_not)
t_wall=(((volume_of_container/2)-radius)**2)/(2*d_not)


# x=np.random.uniform(-1,1,size=(no_of_particles,2))
# m=np.sqrt(np.square(x[:,0])+np.square(x[:,1]))
# x[:,0]=x[:,0]/m
# x[:,1]=x[:,1]/m





initial_position=np.random.rand(no_of_particles,2)*volume_of_container
x_,y_=2*(initial_position[:,0]-volume_of_container/2)/volume_of_container,2*(initial_position[:,1]-volume_of_container/2)/volume_of_container
initial_position[:,0],initial_position[:,1]=((x_*np.sqrt(1-(np.square(y_)/2)))*radius)+((volume_of_container)/2),((y_*np.sqrt(1-(np.square(x_)/2)))*radius)+((volume_of_container)/2)
direction=np.random.normal(0.0,sigma,size=(no_of_particles,2))
starting_position=initial_position.copy()
time_vector=[0]*no_of_particles
min_time=float('inf')



fig,ax=plt.subplots()
scatter=ax.scatter(initial_position[:,0],initial_position[:,1],marker='o',s=5)
ax.set_xlim(0,volume_of_container)
ax.set_ylim(0,volume_of_container)

membrane=patches.Circle((volume_of_container/2,volume_of_container/2),radius=radius,fill=True,facecolor='lightblue',alpha=0.3,edgecolor='red',linestyle='--',linewidth=3)

ax.add_patch(membrane)
plt.gca().set_aspect('equal',adjustable='box')



d_old=[0]*no_of_particles
for steps in range(time):
    ax.set_title(f'{steps}')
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
                        initial_position[i][0]=2*volume_of_container-xp
                if(yp>volume_of_container):
                        initial_position[i][1]=2*volume_of_container-yp

            
                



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

                o=radius-distance

                initial_position[l,0]=(volume_of_container/2)+nx*(radius+o)
                initial_position[l,1]=(volume_of_container/2)+ny*(radius+o)

        if(all(time_vector)==1):
            min_time=min(steps,min_time)         
                    
                



    d_old=d_new.copy()

    if(steps>3*t_membrane and steps<(t_wall/5)):
        intermediate_postion=initial_position
    
        avg_delta_X=(sum(intermediate_postion[:,0])-sum(starting_position[:,0]))/no_of_particles
        avg_delta_y=(sum(intermediate_postion[:,1])-sum(starting_position[:,1]))/no_of_particles
    
        delta_position[:,0]=intermediate_postion[:,0]-starting_position[:,0]-avg_delta_X
        delta_position[:,1]=intermediate_postion[:,1]-starting_position[:,1]-avg_delta_y
    
        c_xx.append(sum((delta_position[:,0]**2))/no_of_particles)
        c_yy.append(sum((delta_position[:,1]**2))/no_of_particles)
    
        c_xy.append(sum(delta_position[:,0]*delta_position[:,1])/no_of_particles)
    


    scatter.set_offsets(initial_position)
    initial_position+=direction

    if not plt.fignum_exists(fig.number):
        break

    # x=np.random.uniform(-1,1,size=(no_of_particles,2))
    # m=np.sqrt(np.square(x[:,0])+np.square(x[:,1]))
    # x[:,0]=x[:,0]/m
    # x[:,1]=x[:,1]/m

    direction=np.random.normal(0.0,sigma,size=(no_of_particles,2))

    # direction=x*speed
    plt.pause(0.001)

plt.show()
average_time=min_time/no_of_particles
d_effective=radius**2/(8*average_time)

print(min_time)
print(f'max no of collisions ={max(collisions)}')
print(f'total no of collisions={sum(collisions)}')
print(f'average no of collisions per particle={statistics.mean(collisions)}')
print(f'average no of collisions per second={sum(collisions)/time}')

plt.close('all')


t=np.linspace(3*t_membrane,t_wall/5,len(c_xx))



mxx,cxx=np.polyfit(t,c_xx,deg=1)
myy,cyy=np.polyfit(t,c_yy,deg=1)
mxy,cxy=np.polyfit(t,c_xy,deg=1)

dxx=mxx/2
dyy=myy/2
dxy=mxy/2






fig,axis=plt.subplots(1,3,figsize=(10,5))

axis[0].scatter(t,c_xx,color='red')
axis[0].plot(t,mxx*t+cxx,'r--',label=f'Slope $m_{{xx}}={mxx:.4f}$\n$D_{{xx}}={dxx:.4f}$')
axis[0].set_title("Displacement Variance $C_{xx}(t)$")
axis[0].set_xlabel("Time ($t$)")
axis[0].set_ylabel(r"$C_{xx}$")
axis[0].grid(True,linestyle='--')


axis[1].scatter(t,c_yy,color='b')
axis[1].plot(t,myy*t+cyy,'b--',label=f'Slope $m_{{yy}}={myy:.4f}$\n$D_{{yy}}={dyy:.4f}$')
axis[1].set_title(r"Displacement Variance $C_{yy}(t)$")
axis[1].set_xlabel("Time ($t$)")
axis[1].set_ylabel(r"$C_{yy}$")
axis[1].grid(True,linestyle='--')


axis[2].scatter(t,c_xy,color='y')
axis[2].plot(t,mxy*t+cxy,'y--',label=f'Slope $m_{{xy}}={mxy:.4f}$\n$D_{{xy}}={dxy:.4f}$')
axis[2].set_title(r"Cross-Covariance $C_{xy}(t)$")
axis[2].set_xlabel("Time ($t$)")
axis[2].set_ylabel(r"$C_{xy}$")
axis[2].grid(True,linestyle='--')



d_tensor=np.array([[dxx,dxy],[dxy,dyy]])

print(d_tensor)
plt.show()
