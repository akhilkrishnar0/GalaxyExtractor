# GalaxyExtractor

PSF-aware galaxy cleaning pipeline.

## Install
pip install .

## CLI
GalaxyExtractor --input a.fits b.fits --output out/



GalaxyExtractor
PSF-Aware Galaxy Cleaning Pipeline
===================================

1. Overview
-----------
GalaxyExtractor is a scientific Python package for cleaning extended galaxy images
by removing contaminating sources (foreground stars, background galaxies, noise)
while preserving astrophysical structure.

It uses modern Astropy + Photutils tools combined with PSF-aware smoothing and
morphological segmentation.

Designed for:
- FITS survey images (g/r/z bands)
- Large-scale survey preprocessing (DESI/LSST-like data)
- Scientific reproducibility

------------------------------------------------------------

2. Scientific Method
---------------------

The pipeline follows these steps:

(1) PSF-aware smoothing
-----------------------
We convolve the image with a Gaussian PSF kernel:

    sigma = FWHM / (2.355 * pixel_scale)

This step reduces high-frequency noise and improves segmentation stability.

(2) Background estimation
-------------------------
We use Astropy Background2D with median estimator:

    B(x,y), RMS(x,y)

This provides spatially varying sky background estimates.

(3) Thresholding
----------------
Detection threshold is defined as:

    threshold = background + N_sigma * RMS

where N_sigma is typically 3–5.

(4) Source detection
--------------------
We use Photutils segmentation:

    detect_sources(image, threshold, npixels)

This produces labeled connected components.

(5) Galaxy identification
-------------------------
We assume the galaxy is the largest connected component:

    galaxy_label = argmax(area(label_i))

This is a robust assumption for isolated galaxy fields.

(6) Morphological masking
-------------------------
We apply binary dilation to ensure PSF wings and faint outskirts are included.

(7) Source removal
------------------
Masked pixels are replaced with estimated local background.

------------------------------------------------------------

3. Installation
----------------

pip install .

or development mode:

pip install -e .

Dependencies:
- numpy
- scipy
- astropy
- photutils
- matplotlib

------------------------------------------------------------

4. Command Line Usage
----------------------

Basic usage:

GalaxyExtractor --input image_g.fits image_r.fits --output outputs/

Output:
- cleaned FITS files saved in output directory

------------------------------------------------------------

5. Python API Usage
-------------------

import numpy as np
from GalaxyExtractor import GalaxyExtractor

img = np.random.rand(200, 200)
cleaned = galclean(img)

------------------------------------------------------------

6. Batch Processing Pipeline
----------------------------

from GalaxyExtractor.pipeline import run_pipeline

run_pipeline(
    inputs=["g.fits", "r.fits", "z.fits"],
    outdir="outputs/"
)

Output structure:

outputs/
    g_cleaned.fits
    r_cleaned.fits
    z_cleaned.fits

------------------------------------------------------------

7. PSF Model Details
--------------------

We use a simplified isotropic Gaussian PSF:

    PSF(x,y) = exp(-(x^2 + y^2) / (2*sigma^2))

This is sufficient for:
- seeing-limited ground-based imaging
- moderate resolution survey data

Future upgrades may include:
- spatially varying PSF
- empirical PSF fitting (PSFEx-like)

------------------------------------------------------------

8. Segmentation Details
-----------------------

We use connected-component labeling via Photutils:

Inputs:
- thresholded image
- minimum pixel area (npixels)

Output:
- labeled segmentation map

We assume:
- galaxy = largest contiguous region
- stars = smaller isolated components

------------------------------------------------------------

9. Limitations
--------------

- Assumes single dominant galaxy per frame
- PSF is simplified Gaussian
- No WCS-aware masking yet
- No deblending of overlapping galaxies

------------------------------------------------------------

10. Future Work
---------------



------------------------------------------------------------

11. Citation (optional)
-----------------------

If used in research:

GalaxyExtractor: PSF-aware galaxy cleaning pipeline, 2026.

------------------------------------------------------------
