import numpy as np
import matplotlib.pyplot as plt 

no_of_points=10000
size_of_container=2
pi=[]
circle=0

dots_x=[]
dots_y=[]
dots_colour=[]




def func():
    fig,axis=plt.subplots(1,2,figsize=(10,5))

    axis[0].set_title('randomly generated points')
    axis[0].set_aspect('equal')
    axis[0].set_xlim([-1,1])
    axis[0].set_ylim([-1,1])

    axis[1].set_title('approximate value of pi')
    axis[1].set_xlim([0,no_of_points])
    axis[1].set_ylim([0,10])
    axis[1].grid()
    return axis
axis=func()

x=np.random.uniform(-1,1,size=(no_of_points,1))
y=np.random.uniform(-1,1,size=(no_of_points,1))

for i in range(no_of_points):
    if np.sqrt(x[i]**2+y[i]**2)<=1:
        circle+=1
        dots_colour.append('red')
    else:
        dots_colour.append('blue')

    dots_x.append(x[i])
    dots_y.append(y[i])

    pi_approx=4*(circle/(i+1))

    pi.append(pi_approx)




    if ((i+1)%100==0) or i+1==no_of_points:
    

        axis[0].scatter(dots_x,dots_y,color=dots_colour,marker='o',s=5)
        axis[0].set_title(f'red dots:{circle},blue dots:{i+1-circle}')

        axis[1].plot(range(len(pi)),pi,"black")
        axis[1].set_title(f'approx pi value:{pi_approx:.4f}')

        plt.draw()
        plt.pause(0.001)





    

plt.show()
# print((circle/no_of_points)*4)