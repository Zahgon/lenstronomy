import numpy as np
import scipy
from lenstronomy.Util import util
from lenstronomy.Util import mask_util as mask_util
import lenstronomy.Util.multi_gauss_expansion as mge
from lenstronomy.Util import analysis_util
from lenstronomy.LensModel.lens_model_extensions import LensModelExtensions
import lenstronomy.Util.constants as const

__all__ = ["LensProfileAnalysis"]


class LensProfileAnalysis(object):
    """Class with analysis routines to compute derived properties of the lens model."""

    def __init__(self, lens_model):
        """

        :param lens_model: LensModel instance
        """
        self._lens_model = lens_model

    def effective_einstein_radius_grid(
        self,
        kwargs_lens,
        center_x=None,
        center_y=None,
        model_bool_list=None,
        grid_num=200,
        grid_spacing=0.05,
        get_precision=False,
        verbose=True,
    ):
        """Computes the radius with mean convergence=1 on a grid.

        :param kwargs_lens: list of lens model keyword arguments
        :param center_x: position of the center (if not set, is attempting to find it from the parameters kwargs_lens)
        :param center_y: position of the center (if not set, is attempting to find it from the parameters kwargs_lens)
        :param model_bool_list: list of booleans indicating the addition (=True) of a model component in computing the
         Einstein radius
        :param grid_num: integer, number of grid points to numerically evaluate the convergence and estimate the
         Einstein radius
        :param grid_spacing: spacing in angular units of the grid
        :param get_precision: If `True`, return the precision of estimated Einstein radius
        :param verbose: if True, indicates warning when Einstein radius can not be computed
        :type verbose: bool
        :return: estimate of the Einstein radius
        """
        pass

    def effective_einstein_radius(
        self, kwargs_lens, r_min=1e-3, r_max=1e1, num_points=30, spherical_model=False
    ):
        """Numerical estimate of the Einstein radius with integral approximation of
        radial convergence profile.

        :param kwargs_lens: list of lens model keyword arguments
        :param r_min: minimum radius of the convergence integrand
        :param r_max: maximum radius of the convergence integrand (should be larger than
            Einstein radius)
        :param num_points: number of radial points in log spacing
        :param spherical_model: if True, assumes the model is spherical and only
            calculates the convergence along one axis (for speed improvements)
        :return: estimate of the Einstein radius
        """
        r_array = np.logspace(np.log10(r_min), np.log10(r_max), num_points)
        if spherical_model is True:
            num_azimuthal_points = 1
        else:
            num_azimuthal_points = 10

        # Define the integrand function for the 1D numerical integration: this is the surface mass density
        # kappa at a given radius r, multiplied by 2*pi*r to account for the circular geometry.
        kappa_r = self.radial_lens_profile(
            r_array,
            kwargs_lens,
            center_x=None,
            center_y=None,
            num_azimuthal_points=num_azimuthal_points,
        )

        return self.effective_einstein_radius_from_radial_profile(r_array, kappa_r)

    @staticmethod
    def effective_einstein_radius_from_radial_profile(r_array, kappa_r):
        """Numerical estimate of the Einstein radius with integral approximation of
        radial convergence profile.

        :param r_array: radius at which convergence is measured
        :param kappa_r: convergence array measured at r_array
        :return: estimate of the Einstein radius
        """
        r_min = r_array.min()
        r_max = r_array.max()
        num_points = len(r_array)
        kappa_r = np.array(kappa_r)
        kappa_r[kappa_r <= 0] = 10 ** (-100)

        # here we make a finer grid interpolation in log-log space
        k_interp = scipy.interpolate.interp1d(np.log10(r_array), np.log10(kappa_r))
        r_array_fine = np.geomspace(r_min, r_max, 10 * num_points)
        kappa_r = 10 ** k_interp(np.log10(r_array_fine))

        # we perform the integral in logarithmic steps of the convergence
        kappa_r = np.array(kappa_r)
        kappa_r_ = (kappa_r[1:] + kappa_r[:-1]) / 2
        r_array_ = (r_array_fine[1:] + r_array_fine[:-1]) / 2
        dlog_r = (np.log10(r_array_fine[2]) - np.log10(r_array_fine[1])) * np.log(10)
        # add the mass within the innermost bin and assume it's constant
        kappa_innermost = kappa_r[0] * np.pi * r_array_fine[0] ** 2

        # the first part is the logarithmic integrand, the second part the circle integrand
        kappa_slice = kappa_r_ * dlog_r * r_array_ * (2 * np.pi * r_array_)
        kappa_slice = np.append(kappa_innermost, kappa_slice)

        kappa_cdf = np.cumsum(kappa_slice)
        # calculate average convergence at radius
        kappa_average = kappa_cdf / (np.pi * r_array_fine**2)

        # we interpolate as the inverse function and evaluate this function for average kappa = 1
        # (assumes monotonic decline in average convergence)
        inv_interp = scipy.interpolate.interp1d(
            np.log10(kappa_average), np.log10(r_array_fine)
        )
        try:
            theta_e = 10 ** inv_interp(0)
        except:
            theta_e = np.nan
        return theta_e

    def local_lensing_effect(
        self, kwargs_lens, ra_pos=0, dec_pos=0, model_list_bool=None
    ):
        """Computes deflection, shear and convergence at (ra_pos,dec_pos) for those part
        of the lens model not included in the main deflector.

        :param kwargs_lens: lens model keyword argument list
        :param ra_pos: RA position where to compute the external effect
        :param dec_pos: DEC position where to compute the external effect
        :param model_list_bool: boolean list indicating which models effect to be added
            to the estimate
        :return: alpha_x, alpha_y, kappa, shear1, shear2
        """
        pass

    def profile_slope(
        self,
        kwargs_lens,
        radius,
        center_x=None,
        center_y=None,
        model_list_bool=None,
        num_points=10,
        alpha_differentials=True,
    ):
        """Computes the logarithmic power-law slope of a profile. ATTENTION: this is not
        an observable!

        :param kwargs_lens: lens model keyword argument list
        :param radius: radius from the center where to compute the logarithmic slope
            (angular units
        :param center_x: center of profile from where to compute the slope
        :param center_y: center of profile from where to compute the slope
        :param model_list_bool: bool list, indicate which part of the model to consider
        :param num_points: number of estimates around the Einstein radius
        :param alpha_differentials: if True, uses the deflection angle differentials,
            else the convergence differentials
        :type alpha_differentials: bool
        :return: logarithmic power-law slope
        """
        pass

    def mst_invariant_differential(
        self,
        kwargs_lens,
        radius,
        center_x=None,
        center_y=None,
        model_list_bool=None,
        num_points=10,
    ):
        """Average of the radial stretch differential in radial direction, divided by
        the radial stretch factor.

        .. math::
            \\xi = \\frac{\\partial \\lambda_{\\rm rad}}{\\partial r} \\frac{1}{\\lambda_{\\rm rad}}

        This quantity is invariant under the MST.
        The specific definition is provided by Birrer 2021. Equivalent (proportional) definitions are provided by e.g.
        Kochanek 2020, Sonnenfeld 2018.

        :param kwargs_lens: lens model keyword argument list
        :param radius: radius from the center where to compute the MST invariant differential
        :param center_x: center position
        :param center_y: center position
        :param model_list_bool: indicate which part of the model to consider
        :param num_points: number of estimates around the radius
        :return: xi
        """
        pass

    def radial_lens_profile(
        self,
        r_list,
        kwargs_lens,
        center_x=None,
        center_y=None,
        model_bool_list=None,
        num_azimuthal_points=20,
    ):
        """

        :param r_list: list of radii to compute the spherically averaged lens light profile
        :param center_x: center of the profile
        :param center_y: center of the profile
        :param kwargs_lens: lens parameter keyword argument list
        :param model_bool_list: bool list or None, indicating which profiles to sum over
        :param num_azimuthal_points: number of points equally spaced azimuthally to create an average
        :type num_azimuthal_points: int
        :return: flux amplitudes at r_list radii azimuthally averaged
        """
        center_x, center_y = analysis_util.profile_center(
            kwargs_lens, center_x, center_y
        )

        r_list = np.array(r_list)
        r = (np.ones((num_azimuthal_points, len(r_list))) * r_list).T

        cos_angle, sin_angle = util.points_on_circle(1, num_points=num_azimuthal_points)
        x = (r * cos_angle).flatten()
        y = (r * sin_angle).flatten()

        f_r = self._lens_model.kappa(
            x + center_x, y + center_y, kwargs=kwargs_lens, k=model_bool_list
        )
        f_r = f_r.reshape((len(r_list), num_azimuthal_points))
        kappa_list = np.average(f_r, axis=1)

        return kappa_list.tolist()

    def multi_gaussian_lens(
        self, kwargs_lens, center_x=None, center_y=None, model_bool_list=None, n_comp=20
    ):
        """Multi-gaussian lens model in convergence space.

        :param kwargs_lens:
        :param n_comp:
        :return:
        """
        pass

    def mass_fraction_within_radius(
        self, kwargs_lens, center_x, center_y, theta_E, numPix=100
    ):
        """Computes the mean convergence of all the different lens model components
        within a spherical aperture.

        :param kwargs_lens: lens model keyword argument list
        :param center_x: center of the aperture
        :param center_y: center of the aperture
        :param theta_E: radius of aperture
        :return: list of average convergences for all the model components
        """
        pass

    def convergence_peak(
        self,
        kwargs_lens,
        model_bool_list=None,
        grid_num=200,
        grid_spacing=0.01,
        center_x_init=0,
        center_y_init=0,
    ):
        """Computes the maximal convergence position on a grid and returns its
        coordinate.

        :param kwargs_lens: lens model keyword argument list
        :param model_bool_list: bool list (optional) to include certain models or not
        :return: center_x, center_y
        """
        pass

    def m_delta_crit(self, kwargs_lens, z_lens, z_source, cosmo, delta_crit=200):
        """Calculates the mass enclosed an average of delta_crit above the critical
        background density.

        :param kwargs_lens: list of lens model dictionary
        :param z_lens: redshift of the deflector
        :param z_source: redshift of the source (for lens model conventions)
        :param cosmo: ~astropy.cosmology instance
        :param delta_crit: relative overdensity relative to the critical density of the
            universe
        :return: m(<delta_crit) [M_sol], r(delta_crit) [arcsec]
        """
        pass


def einstein_radius_from_grid(
    kappa,
    x_grid,
    y_grid,
    grid_spacing,
    grid_num,
    center_x=0,
    center_y=0,
    get_precision=False,
    verbose=True,
):
    """Computes the radius with mean convergence=1.

    :param kappa: convergence calculated on a grid
    :param x_grid: x-value of grid points
    :param y_grid: y-value of grid points
    :param grid_spacing: spacing of grid points
    :param grid_num: number of grid points
    :param center_x: x-center of profile from where to measure circular averaged
        convergence
    :param center_y: y-center of profile from where to measure circular averaged
        convergence
    :param get_precision: if True, returns Einstein radius and expected numerical
        precision
    :param verbose: if True, indicates warning when Einstein radius can not be computed
    :type verbose: bool
    :return: einstein radius
    """
    pass
