from photutils.background import Background2D, MedianBackground

def estimate_background(data, box_size=50):
    bkg=Background2D(data,box_size=box_size,filter_size=3,bkg_estimator=MedianBackground())
    return bkg.background,bkg.background_rms
