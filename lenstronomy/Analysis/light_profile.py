import copy
import numpy as np
import lenstronomy.Util.util as util
import lenstronomy.Util.analysis_util as analysis_util
import lenstronomy.Util.multi_gauss_expansion as mge

__all__ = ["LightProfileAnalysis"]


class LightProfileAnalysis(object):
    """Class with analysis routines to compute derived properties of the lens model."""

    def __init__(self, light_model):
        """

        :param light_model: LightModel instance
        """
        self._light_model = light_model

    def ellipticity(
        self,
        kwargs_light,
        grid_spacing,
        grid_num,
        center_x=None,
        center_y=None,
        model_bool_list=None,
        num_iterative=10,
        iterative=False,
    ):
        """Make sure that the window covers all the light, otherwise the moments may
        give a too low answers.

        :param kwargs_light: keyword argument list of profiles
        :param center_x: center of profile, if None takes it from the first profile in
            kwargs_light
        :param center_y: center of profile, if None takes it from the first profile in
            kwargs_light
        :param model_bool_list: list of booleans to select subsets of the profile
        :param grid_spacing: grid spacing over which the moments are computed
        :param grid_num: grid size over which the moments are computed
        :param iterative: if True iteratively adopts an eccentric mask to overcome edge
            effects
        :type iterative: boolean
        :param num_iterative: number of iterative changes in ellipticity
        :type num_iterative: int
        :return: eccentricities e1, e2
        """
        pass

    def half_light_radius(
        self,
        kwargs_light,
        grid_spacing,
        grid_num,
        center_x=None,
        center_y=None,
        model_bool_list=None,
    ):
        """Computes numerically the half-light-radius of the deflector light and the
        total photon flux.

        :param kwargs_light: keyword argument list of profiles
        :param center_x: center of profile, if None takes it from the first profile in
            kwargs_light
        :param center_y: center of profile, if None takes it from the first profile in
            kwargs_light
        :param model_bool_list: list of booleans to select subsets of the profile
        :param grid_spacing: grid spacing over which the moments are computed
        :param grid_num: grid size over which the moments are computed
        :return: half-light radius
        """
        pass

    def radial_light_profile(
        self, r_list, kwargs_light, center_x=None, center_y=None, model_bool_list=None
    ):
        """

        :param r_list: list of radii to compute the spherically averaged lens light profile
        :param center_x: center of the profile
        :param center_y: center of the profile
        :param kwargs_light: lens light parameter keyword argument list
        :param model_bool_list: bool list or None, indicating which profiles to sum over
        :return: flux amplitudes at r_list radii spherically averaged
        """
        pass

    def multi_gaussian_decomposition(
        self,
        kwargs_light,
        model_bool_list=None,
        n_comp=20,
        center_x=None,
        center_y=None,
        r_h=None,
        grid_spacing=0.02,
        grid_num=200,
    ):
        """Multi-gaussian decomposition of the lens light profile (in 1-dimension)

        :param kwargs_light: keyword argument list of profiles
        :param center_x: center of profile, if None takes it from the first profile in
            kwargs_light
        :param center_y: center of profile, if None takes it from the first profile in
            kwargs_light
        :param model_bool_list: list of booleans to select subsets of the profile
        :param grid_spacing: grid spacing over which the moments are computed for the
            half-light radius
        :param grid_num: grid size over which the moments are computed
        :param n_comp: maximum number of Gaussian's in the MGE
        :param r_h: float, half light radius to be used for MGE (optional, otherwise
            using a numerical grid)
        :return: amplitudes, sigmas, center_x, center_y
        """
        pass

    def multi_gaussian_decomposition_ellipse(
        self,
        kwargs_light,
        model_bool_list=None,
        center_x=None,
        center_y=None,
        grid_num=100,
        grid_spacing=0.05,
        n_comp=20,
    ):
        """
        MGE with ellipticity estimate.
        Attention: numerical grid settings for ellipticity estimate and radial MGE may not necessarily be the same!

        :param kwargs_light: keyword argument list of profiles
        :param center_x: center of profile, if None takes it from the first profile in kwargs_light
        :param center_y: center of profile, if None takes it from the first profile in kwargs_light
        :param model_bool_list: list of booleans to select subsets of the profile
        :param grid_spacing: grid spacing over which the moments are computed
        :param grid_num: grid size over which the moments are computed
        :param n_comp: maximum number of Gaussians in the MGE
        :return: keyword arguments of the elliptical multi Gaussian profile in lenstronomy conventions
        """
        pass

    def flux_components(self, kwargs_light, grid_num=400, grid_spacing=0.01):
        """Computes the total flux in each component of the model.

        :param kwargs_light:
        :param grid_num:
        :param grid_spacing:
        :return:
        """
        pass
