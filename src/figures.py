
import matplotlib.pyplot as plt
# plt.ion()
from matplotlib import rc
rc('text', usetex=True)
plt.rc('font', size=16)
plt.rc('axes', titlesize=16)
plt.rc('axes', labelsize=16)
plt.rc('xtick', labelsize=16)
plt.rc('ytick', labelsize=16)
plt.rc('legend', fontsize=16)
plt.rc('figure', titlesize=16) 



###
# Simple figure to plot position trajectories as curves in 3D
### 
def fig_position_trajectories(times, position_trajectories):
    N = position_trajectories.shape[1]
    
    fig = plt.figure(figsize=(12, 6))
    ax = fig.add_subplot(projection='3d')

    for i in range(N):
        ax.plot(position_trajectories[:, i, 0], position_trajectories[:, i, 1], position_trajectories[:, i, 2])

    plt.show()