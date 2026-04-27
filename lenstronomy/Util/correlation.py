__author__ = "sibirrer"

from scipy import fftpack
import numpy as np
import lenstronomy.Util.analysis_util as analysis_util

from lenstronomy.Util.package_util import exporter

export, __all__ = exporter()


@export
def correlation_2D(image):
    """#TODO document normalization output in units

    :param image: 2d image
    :return: 2d fourier transform
    """
    pass


@export
def power_spectrum_2d(image):
    """

    :param image: 2d numpy array
    :return: 2d power spectrum in frequency units of the pixels
    """
    pass


@export
def power_spectrum_1d(image):
    """

    :param image: 2d numpy array
    :return: 1d radially averaged power spectrum of image in frequency units of pixels, radius in units of pixels
    """
    pass
