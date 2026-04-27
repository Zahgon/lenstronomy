import numpy as np
import copy
from scipy.interpolate import interp1d
from lenstronomy.LightModel.light_model import LightModel

__all__ = ["LightProfile"]


class LightProfile(object):
    """Class to deal with the light distribution for GalKin.

    In particular, this class allows for:
     - (faster) interpolated calculation for a given profile (for a range that the Jeans equation is computed)
     - drawing 3d and 2d distributions from a given (spherical) profile
       (within bounds where the Jeans equation is expected to be accurate)
     - 2d projected profiles within the 3d integration range (truncated)
    """

    def __init__(
        self,
        profile_list,
        profile_kwargs_list=None,
        interpol_grid_num=2000,
        max_interpolate=1000,
        min_interpolate=0.001,
        max_draw=None,
    ):
        """

        :param profile_list: list of light profiles for LightModel module (must support light_3d() functionalities)
        :param profile_kwargs_list: list of dicts, keyword arguments used to initialize light profile
            classes in the same order of the profile_list. If any of the profile_kwargs are None,
            then that profile will be initialized using default settings.
        :param interpol_grid_num: int; number of interpolation steps (logarithmically between min and max value)
        :param max_interpolate: float; maximum interpolation of 3d light profile
        :param min_interpolate: float; minimum interpolate (and also drawing of light profile)
        :param max_draw: float; (optional) if set, draws up to this radius, else uses max_interpolate value
        """

        self.light_model = LightModel(
            light_model_list=profile_list, profile_kwargs_list=profile_kwargs_list
        )
        self._interp_grid_num = interpol_grid_num
        self._max_interpolate = max_interpolate
        self._min_interpolate = min_interpolate
        if max_draw is None:
            max_draw = max_interpolate
        self._max_draw = max_draw

    def light_3d(self, r, kwargs_list):
        """Three-dimensional light profile.

        :param r: 3d radius
        :param kwargs_list: list of keyword arguments of light profiles (see
            LightModule)
        :return: flux per 3d volume at radius r
        """
        pass

    def light_3d_interp(self, r, kwargs_list, new_compute=False):
        """Interpolated three-dimensional light profile within bounds [min_interpolate,
        max_interpolate] in logarithmic units with interpol_grid_num numbers of
        interpolation steps.

        :param r: 3d radius
        :param kwargs_list: list of keyword arguments of light profiles (see
            LightModule)
        :param new_compute: boolean, if True, re-computes the interpolation (becomes
            valid with updated kwargs_list argument)
        :return: flux per 3d volume at radius r
        """
        pass

    def light_2d(self, R, kwargs_list):
        """Projected light profile (integrated to infinity in the projected axis)

        :param R: projected 2d radius
        :param kwargs_list: list of keyword arguments of light profiles (see
            LightModule)
        :return: projected surface brightness
        """
        pass

    def _circularize_kwargs(self, kwargs_list):
        """

        :param kwargs_list: list of keyword arguments of light profiles (see LightModule)
        :return: circularized arguments
        """
        pass

    def _light_2d_finite_single(self, R, kwargs_list):
        """Projected light profile (integrated to FINITE 3d boundaries from the
        max_interpolate) for a single float number of R.

        :param R: projected 2d radius (between min_interpolate and max_interpolate)
        :param kwargs_list: list of keyword arguments of light profiles (see
            LightModule)
        :return: projected surface brightness
        """
        pass

    def light_2d_finite(self, R, kwargs_list):
        """Projected light profile (integrated to FINITE 3d boundaries from the
        max_interpolate)

        :param R: projected 2d radius (between min_interpolate and max_interpolate
        :param kwargs_list: list of keyword arguments of light profiles (see
            LightModule)
        :return: projected surface brightness
        """
        pass

    def draw_light_2d_linear(self, kwargs_list, n=1, new_compute=False):
        """Constructs the CDF and draws from it random realizations of projected radii R
        The interpolation of the CDF is done in linear projected radius space.

        :param kwargs_list: list of keyword arguments of light profiles (see
            LightModule)
        :param n: int; number of draws
        :param new_compute: boolean, if True, re-computes the interpolation (becomes
            valid with updated kwargs_list argument)
        :return: draw of projected radius for the given light profile distribution
        """
        pass

    def draw_light_2d(self, kwargs_list, n=1, new_compute=False):
        """Constructs the CDF and draws from it random realizations of projected radii R
        CDF is constructed in logarithmic projected radius spacing.

        :param kwargs_list: light model keyword argument list
        :param n: int, number of draws per functino call
        :param new_compute: re-computes the interpolated CDF
        :return: realization of projected radius following the distribution of the light
            model
        """
        pass

    def draw_light_3d(self, kwargs_list, n=1, new_compute=False):
        """Constructs the CDF and draws from it random realizations of 3D radii r.

        :param kwargs_list: light model keyword argument list
        :param n: int, number of draws per function call
        :param new_compute: re-computes the interpolated CDF
        :return: realization of projected radius following the distribution of the light
            model
        """
        pass

    def delete_cache(self):
        """Deletes cached interpolation function of the CDF for a specific light
        profile.

        :return: None
        """
        pass
