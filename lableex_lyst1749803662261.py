import matplotlib.pyplot as plt
import numpy as np


xaxis=np.array([10,15,20,25,30,35,40])
yaxis=np.array([100,150,200,250,300,350,400])

plt.plot(xaxis,yaxis)
plt.title("Sales Data")
plt.xlabel("Production(in lakh)")
plt.ylabel("Sale (in thousands)")
plt.grid()
plt.show()