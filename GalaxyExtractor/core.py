import numpy as np
from .background import estimate_background
from .segmentation import make_segmentation,make_mask
from .psf import psf_convolve

def GalaxyExtractor(data,std_level=4,min_size=0.01,fwhm=3.0,pixel_scale=1.0, psf_file=None):
    psf=psf_convolve(data,fwhm,pixel_scale,psf_file=psf_file)
    bkg,rms=estimate_background(psf)
    thr=bkg+std_level*rms
    segm=make_segmentation(psf,thr,npixels=int(min_size*data.size))
    if segm is None:
        return data
    mask=make_mask(segm)
    out=data.copy()
    out[mask]=bkg
    return out
