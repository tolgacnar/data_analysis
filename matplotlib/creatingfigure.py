import matplotlib.pyplot as plt
import numpy as np

x= np.linspace(-10,9,20)
y=x**3
z=x**2
"""
figure = plt.figure()

axes_cube=figure.add_axes([0.1,0.1,0.8,0.8])
axes_square=figure.add_axes([0.15,0.6,0.25,0.25])
axes_cube.plot(x,y,"b")
axes_cube.set_xlabel("x ekseni")
axes_cube.set_ylabel("y ekseni")
axes_cube.set_title("Kübik Fonksiyon")

axes_square.plot(x,z,"r")
axes_square.set_xlabel("x ekseni")
axes_square.set_ylabel("y ekseni")
axes_square.set_title("Kare Fonksiyon")
"""
"""
figure = plt.figure()

axes = figure.add_axes([0,0,1,1])
axes.plot(x,z,"r",label="kare")
axes.plot(x,y,"b",label="küp")
axes.set_xlabel("x ekseni")
axes.set_ylabel("y ekseni")
axes.set_title("Fonksiyonlar")
plt.legend(loc=4)
"""

fig,axes=plt.subplots(nrows=2,ncols=1,figsize=(8,4))

axes[0].plot(x,y,"g")
axes[0].set_title("kübik Fonksiyon")
axes[0].set_xlabel("x ekseni")
axes[0].set_ylabel("y ekseni")

axes[1].plot(x,z,"r")
axes[1].set_title("Kare Fonksiyon")
axes[1].set_xlabel("x ekseni")
axes[1].set_ylabel("y ekseni")

plt.tight_layout()

fig.savefig("figure.png")


  
plt.show()