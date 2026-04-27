import numpy as np
import copy
import lenstronomy.Util.mask_util as mask_util
from lenstronomy.Util import param_util

from lenstronomy.Util.package_util import exporter

export, __all__ = exporter()


@export
def half_light_radius(lens_light, x_grid, y_grid, center_x=0, center_y=0):
    """

    :param lens_light: array of surface brightness
    :param x_grid: x-axis coordinates
    :param y_grid: y-axis coordinates
    :param center_x: center of light
    :param center_y: center of light
    :return:
    """
    pass


@export
def radial_profile(light_grid, x_grid, y_grid, center_x=0, center_y=0, n=None):
    """Computes radial profile.

    :param light_grid: array of surface brightness
    :param x_grid: x-axis coordinates
    :param y_grid: y-axis coordinates
    :param center_x: center of light
    :param center_y: center of light
    :param n: number of discrete steps
    :return: I(r), r with r in units of the coordinate grid
    """
    pass


@export
def azimuthalAverage(image, center=None):
    """Calculate the azimuthally averaged radial profile.

    image - The 2D image
    center - The [x,y] pixel coordinates used as the center. The default is None, which then uses the center of the
    image (including fractional pixels).
    :return: I(r) (averaged), r of bin edges in units of pixels of the 2D image
    """
    pass


@export
def moments(I_xy_input, x, y):
    """Compute quadrupole moments from a light distribution.

    :param I_xy_input: light distribution
    :param x: x-coordinates of I_xy
    :param y: y-coordinates of I_xy
    :return: Q_xx, Q_xy, Q_yy
    """
    pass


@export
def _ellipticities(I_xy, x, y):
    """Compute ellipticities of a light distribution.

    :param I_xy: surface brightness I(x, y) as array
    :param x: x-coordinates in same shape as I_xy
    :param y: y-coordinates in same shape as I_xy
    :return: reduced shear moments g1, g2
    """
    pass


@export
def ellipticities(
    I_xy, x_grid, y_grid, num_iterative=30, iterative=False, center_x=0, center_y=0
):
    """

    :param I_xy: surface brightness I(x, y) as array
    :param x_grid: x-coordinates in same shape as I_xy
    :param y_grid: y-coordinates in same shape as I_xy
    :param iterative: if True iteratively adopts an eccentric mask to overcome edge effects
    :type iterative: boolean
    :param num_iterative: number of iterative changes in ellipticity
    :type num_iterative: int
    :return: e1, e2 eccentricities
    """
    pass


@export
def bic_model(logL, num_data, num_param):
    """Bayesian information criteria.

    :param logL: log likelihood value
    :param num_data: numbers of data
    :param num_param: numbers of model parameters
    :return: BIC value
    """
    pass


@export
def profile_center(kwargs_list, center_x=None, center_y=None):
    """Utility routine that results in the centroid estimate for the profile estimates.

    :param kwargs_list: light parameter keyword argument list (can be light or mass)
    :param center_x: None or center
    :param center_y: None or center
    :return: center_x, center_y
    """
    if center_x is None or center_y is None:
        if "center_x" in kwargs_list[0]:
            center_x = kwargs_list[0]["center_x"]
            center_y = kwargs_list[0]["center_y"]
        else:
            raise ValueError(
                "The center has to be provided as a function argument or the first profile in the list"
                " must come with a center."
            )
    return center_x, center_y
