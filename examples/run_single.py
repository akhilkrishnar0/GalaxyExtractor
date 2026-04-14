import numpy as np
import matplotlib.pyplot as plt

from GalaxyExtractor.io import read_fits
from GalaxyExtractor.core import GalaxyExtractor
from GalaxyExtractor.psf import psf_kernel


def plot_results(original, cleaned, psf=None, title="Galaxy Cleaning Result"):

    residual = original - cleaned

    fig, ax = plt.subplots(1, 4, figsize=(16, 4))

    im0 = ax[0].imshow(original, origin="lower", cmap="gray")
    ax[0].set_title("Original")
    plt.colorbar(im0, ax=ax[0], fraction=0.046)

    im1 = ax[1].imshow(cleaned, origin="lower", cmap="gray")
    ax[1].set_title("Cleaned")
    plt.colorbar(im1, ax=ax[1], fraction=0.046)

    im2 = ax[2].imshow(residual, origin="lower", cmap="RdBu")
    ax[2].set_title("Residual")
    plt.colorbar(im2, ax=ax[2], fraction=0.046)

    if psf is not None:
        im3 = ax[3].imshow(psf, origin="lower", cmap="inferno")
        ax[3].set_title("PSF Kernel")
        plt.colorbar(im3, ax=ax[3], fraction=0.046)
    else:
        ax[3].axis("off")

    for a in ax:
        a.axis("off")

    plt.suptitle(title)
    plt.tight_layout()
    plt.show()


def main():

    # ---------------------------
    # 1. INPUT FILE
    # ---------------------------
    fits_file = "data/example_galaxy.fits"

    data, header = read_fits(fits_file)

    # ---------------------------
    # 2. PSF (optional example)
    # ---------------------------
    psf_file = None  # or "data/psf.fits"

    psf = None
    if psf_file:
        psf = psf_kernel(psf_file=psf_file)

    # ---------------------------
    # 3. RUN GALAXY CLEANER
    # ---------------------------
    extractor = GalaxyExtractor(
        fwhm=3.0,
        pixel_scale=1.0,
        psf_file=psf_file
    )

    cleaned = extractor.run(data)

    # ---------------------------
    # 4. SAVE OUTPUT (optional)
    # ---------------------------
    from GalaxyExtractor.io import write_fits

    write_fits(cleaned, header, "outputs/example_cleaned.fits", overwrite=True)

    # ---------------------------
    # 5. PLOTS
    # ---------------------------
    plot_results(data, cleaned, psf=psf, title="GalaxyExtractor Demo")


if __name__ == "__main__":
    main()
