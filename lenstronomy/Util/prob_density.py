__author__ = "sibirrer"

from scipy import stats
import numpy as np

from lenstronomy.Util.package_util import exporter

export, __all__ = exporter()


@export
class SkewGaussian(object):
    """Class for the Skew Gaussian distribution."""

    def pdf(self, x, e=0.0, w=1.0, a=0.0):
        """
        probability density function
        see: https://en.wikipedia.org/wiki/Skew_normal_distribution

        :param x: input value
        :param e:
        :param w:
        :param a:
        :return:
        """
        pass

    def pdf_skew(self, x, mu, sigma, skw):
        """Function with different parameterisation.

        :param x:
        :param mu: mean
        :param sigma: sigma
        :param skw: skewness
        :return:
        """
        pass

    def _delta_skw(self, skw):
        """

        :param skw: skewness parameter
        :return: delta
        """
        pass

    def _alpha_delta(self, delta):
        """

        :param delta: delta parameter
        :return: alpha (a)
        """
        pass

    def _w_sigma_delta(self, sigma, delta):
        """Invert variance.

        :param sigma:
        :param delta:
        :return: w parameter
        """
        pass

    def _e_mu_w_delta(self, mu, w, delta):
        """

        :param mu:
        :param w:
        :param delta:
        :return: epsilon (e)
        """
        pass

    def map_mu_sigma_skw(self, mu, sigma, skw):
        """Map to parameters e, w, a.

        :param mu: mean
        :param sigma: standard deviation
        :param skw: skewness
        :return: e, w, a
        """
        pass


@export
class KDE1D(object):
    """Class that allows to compute likelihoods based on a 1-d posterior sample."""

    def __init__(self, values):
        """

        :param values: 1d numpy array of points representing a PDF
        """
        self._points = values
        self._kernel = stats.gaussian_kde(values)

    def likelihood(self, x):
        """

        :param x: position where to evaluate the density
        :return: likelihood given the sample distribution
        """

        dens = self._kernel.evaluate(points=x)
        return dens


@export
def compute_lower_upper_errors(sample, num_sigma=1):
    """Computes the upper and lower sigma from the median value. This functions gives
    good error estimates for skewed pdf's.

    :param sample: 1-D sample
    :param num_sigma: integer, number of sigmas to be returned
    :return: median, lower_sigma, upper_sigma
    """
    pass
