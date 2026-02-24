import numpy as np

x=[1,1,1,1]
w=[0.5,0.5,0.5]
eta=0.1


def sigma(x,w):
    return np.dot(x[0:3], w)
    

def wigma(x,w,eta):
    nw=[]
    for i in range (len(w)):
                    xi=x[i]
                    nw.append( w[i] + eta*(x[-1]-sigma(x,w))*(-sigma(x,w)*(1-sigma(x,w)))*xi)