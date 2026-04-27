__author__ = "sibirrer"

import numpy as np

from lenstronomy.Util.package_util import exporter

export, __all__ = exporter()


@export
def hyp_2F1(a, b, c, z):
    """
    http://docs.sympy.org/0.7.1/modules/mpmath/functions/hypergeometric.html
    """
    import mpmath as mp

    return mp.hyp2f1(a, b, c, z)


@export
def displace_PSF_gaussian(x, y, FWHM):
    """

    :param x: x-coord (arc sec)
    :param y: y-coord (arc sec)
    :param FWHM: psf size (arc sec)
    :return: x', y' random displaced according to psf
    """
    pass


@export
def moffat_r(r, alpha, beta):
    """Moffat profile.

    :param r: radial coordinate
    :param alpha: Moffat parameter
    :param beta: exponent
    :return: Moffat profile
    """
    pass


@export
def moffat_fwhm_alpha(FWHM, beta):
    """Computes alpha parameter from FWHM and beta for a Moffat profile.

    :param FWHM: full width at half maximum
    :param beta: beta parameter of Moffat profile
    :return: alpha parameter of Moffat profile
    """
    pass


@export
def draw_moffat_r(FWHM, beta):
    """

    :param FWHM: full width at half maximum
    :param beta: Moffat beta parameter
    :return: draw from radial Moffat distribution
    """
    pass


@export
def displace_PSF_moffat(x, y, FWHM, beta):
    """

    :param x: x-coordinate of light ray
    :param y: y-coordinate of light ray
    :param FWHM: full width at half maximum
    :param beta: Moffat beta parameter
    :return: displaced ray by PSF
    """
    pass


@export
def draw_cdf_Y(beta):
    """Draw c.d.f for Moffat function according to Berge et al. Ufig paper, equation B2
    cdf(Y) = 1-Y**(1-beta)

    :return:
    """
    pass


@export
def project2d_random(r):
    """Draws a random projection from radius r in 2d and 1d.

    :param r: 3d radius
    :return: R, x, y
    """
    pass


@export
def draw_xy(R):
    """

    :param R: projected radius
    :return:
    """
    pass


@export
def draw_hernquist(a):
    """

    :param a: 0.551*r_eff
    :return: realisation of radius of Hernquist luminosity weighting in 3d
    """
    pass
