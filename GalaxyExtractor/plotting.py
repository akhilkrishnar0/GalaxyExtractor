import matplotlib.pyplot as plt

def plot_result(o,c):
    r=o-c
    fig,ax=plt.subplots(1,3,figsize=(10,4))
    ax[0].imshow(o,origin='lower',cmap='gray')
    ax[1].imshow(c,origin='lower',cmap='gray')
    ax[2].imshow(r,origin='lower',cmap='RdBu')
    for a in ax:a.axis('off')
    plt.tight_layout();plt.show()
