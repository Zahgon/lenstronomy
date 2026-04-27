import lenstronomy.Util.util as util
import lenstronomy.Util.image_util as image_util

import numpy as np

from lenstronomy.Util.package_util import exporter

export, __all__ = exporter()


@export
def data_configure_simple(
    numPix,
    deltaPix,
    exposure_time=None,
    background_rms=None,
    center_ra=0,
    center_dec=0,
    inverse=False,
):
    """Configures the data keyword arguments with a coordinate grid centered at zero.

    :param numPix: number of pixel (numPix x numPix)
    :param deltaPix: pixel size (in angular units)
    :param exposure_time: exposure time
    :param background_rms: background noise (Gaussian sigma)
    :param center_ra: RA at the center of the image
    :param center_dec: DEC at the center of the image
    :param inverse: if True, coordinate system is ra to the left, if False, to the right
    :return: keyword arguments that can be used to construct a Data() class instance of
        lenstronomy
    """
    pass


@export
def simulate_simple(
    image_model_class,
    kwargs_lens=None,
    kwargs_source=None,
    kwargs_lens_light=None,
    kwargs_ps=None,
    no_noise=False,
    source_add=True,
    lens_light_add=True,
    point_source_add=True,
):
    """

    :param image_model_class:
    :param kwargs_lens:
    :param kwargs_source:
    :param kwargs_lens_light:
    :param kwargs_ps:
    :param no_noise:
    :param source_add:
    :param lens_light_add:
    :param point_source_add:
    :return:
    """
    pass
