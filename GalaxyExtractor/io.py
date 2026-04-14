from astropy.io import fits

def read_fits(p):
    return fits.getdata(p),fits.getheader(p)

def write_fits(data,header,p):
    fits.writeto(p,data,header,overwrite=True)
