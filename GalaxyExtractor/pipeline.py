import os
from .core import GalaxyExtractor
from .io import read_fits, write_fits

def run_pipeline(inputs, outdir, psf_file=None, fwhm=3.0, pixel_scale=1.0):

    os.makedirs(outdir, exist_ok=True)

    extractor = GalaxyExtractor(
        fwhm=fwhm,
        pixel_scale=pixel_scale,
        psf_file=psf_file
    )

    for f in inputs:
        d, h = read_fits(f)

        c = extractor.run(d)

        name = os.path.basename(f).replace('.fits', '_cleaned.fits')
        write_fits(c, h, os.path.join(outdir, name), overwrite=True)

        print(f"[DONE] {f} → {name}")
