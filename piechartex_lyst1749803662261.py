import matplotlib.pyplot as plt
import numpy as np

yaxis=np.array([20,30,15,35])
lbs=np.array(["Import","Export","Sales","Finance"])
plt.title("Sales Data")
plt.pie(yaxis,labels=lbs)
plt.show()