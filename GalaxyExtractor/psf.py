import numpy as np
from astropy.io import fits
from astropy.convolution import Gaussian2DKernel, convolve

def psf_kernel(fwhm=3.0,pixel_scale=1.0,psf_file=None):
    if psf_file is not None:
        psf=fits.getdata(psf_file).astype(float)
        psf/=np.sum(psf)
        return psf
    sigma=fwhm/(2.355*pixel_scale)
    return Gaussian2DKernel(sigma).array

def psf_convolve(data,fwhm=3.0,pixel_scale=1.0,psf_file=None):
    kernel=psf_kernel(fwhm,pixel_scale,psf_file)
    return convolve(data,kernel,normalize_kernel=True)
