import numpy as np
from photutils.segmentation import detect_sources
from scipy.ndimage import binary_dilation,generate_binary_structure

def make_segmentation(data,threshold,npixels=20):
    return detect_sources(data,threshold,npixels=npixels)

def largest_label(segm):
    labels,counts=np.unique(segm.data[segm.data>0],return_counts=True)
    return labels[np.argmax(counts)]

def make_mask(segm):
    lab=largest_label(segm)
    m=segm.data==lab
    s=generate_binary_structure(2,1)
    return binary_dilation(m,structure=s,iterations=2)
