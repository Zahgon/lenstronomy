import numpy as np
import copy

from lenstronomy.Util.package_util import exporter

export, __all__ = exporter()


@export
def bkg_noise(
    readout_noise, exposure_time, sky_brightness, pixel_scale, num_exposures=1
):
    """Computes the expected Gaussian background noise of a pixel in units of
    counts/second.

    :param readout_noise: noise added per readout
    :param exposure_time: exposure time per exposure (in seconds)
    :param sky_brightness: counts per second per unit arcseconds square
    :param pixel_scale: size of pixel in units arcseonds
    :param num_exposures: number of exposures (with same exposure time) to be co-added
    :return: estimated Gaussian noise sqrt(variance)
    """
    pass


@export
def flux_noise(cps_pixel, exposure_time):
    """Computes the variance of the shot noise Gaussian approximation of Poisson noise
    term.

    :param cps_pixel: counts per second of the intensity per pixel unit
    :param exposure_time: total exposure time (in units seconds or equivalent unit as
        cps_pixel)
    :return: sqrt(variance) of pixel value
    """
    pass


@export
def magnitude2cps(magnitude, magnitude_zero_point):
    """Converts an apparent magnitude to counts per second.

    The zero point of an instrument, by definition, is the magnitude of an object that produces one count
    (or data number, DN) per second. The magnitude of an arbitrary object producing DN counts in an observation of
    length EXPTIME is therefore:
    m = -2.5 x log10(DN / EXPTIME) + ZEROPOINT

    :param magnitude: astronomical magnitude
    :param magnitude_zero_point: magnitude zero point (astronomical magnitude with 1 count per second)
    :return: counts per second of astronomical object
    """
    pass


@export
def cps2magnitude(cps, magnitude_zero_point):
    """

    :param cps: float, count-per-second
    :param magnitude_zero_point: magnitude zero point
    :return: magnitude for given counts
    """
    pass


@export
def absolute2apparent_magnitude(absolute_magnitude, d_parsec):
    """Converts absolute to apparent magnitudes.

    :param absolute_magnitude: absolute magnitude of object
    :param d_parsec: distance to object in units parsec
    :return: apparent magnitude
    """
    pass


@export
def adu2electrons(adu, ccd_gain):
    """Converts analog-to-digital units into electron counts.

    :param adu: counts in analog-to-digital unit
    :param ccd_gain: CCD gain, meaning how many electrons are counted per unit ADU
    :return: counts in electrons
    """
    pass


@export
def electrons2adu(electrons, ccd_gain):
    """Converts electron counts into analog-to-digital unit.

    :param electrons: number of electrons received on detector
    :param ccd_gain: CCD gain, meaning how many electrons are counted per unit ADU
    :return: adu value in Analog-to-digital units corresponding to electron count
    """
    pass


def magnitude2amplitude(light_model_class, kwargs_light_mag, magnitude_zero_point):
    """Translates astronomical magnitudes to lenstronomy linear 'amp' parameters for
    LightModel objects.

    :param light_model_class: LightModel() class instance
    :param kwargs_light_mag: list of light model parameter dictionary with 'magnitude'
        instead of 'amp'
    :param magnitude_zero_point: magnitude zero point
    :return: list of light model parameter dictionary with 'amp'
    """
    pass
