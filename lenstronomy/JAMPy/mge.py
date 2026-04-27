from lenstronomy.LensModel.lens_model import LensModel
from lenstronomy.LightModel.light_model import LightModel
from lenstronomy.Analysis.lens_profile import LensProfileAnalysis
from lenstronomy.Analysis.light_profile import LightProfileAnalysis
from mgefit import mge_fit_1d as mge
import numpy as np
from copy import deepcopy


class MGEMass:
    def __init__(self, profile_list, kwargs_mge=None):
        """Class to do the MGE fitting of the mass profile, which is needed for the JAM
        modelling. It uses LensProfileAnalysis to obtain the radial convergence, and
        mgefit.mge_fit_1d for the MGE, which is more accurate than the one implemented
        in lenstronomy.

        :param profile_list: list of lens profile names.
        :param kwargs_mge: dictionary with options for the MGE fitting:
            - n_comp: number of Gaussian components to fit (default: 20)
            - r_min: minimum radius for the radial profile in units of the Einstein radius (default: 1e-4)
            - r_max: maximum radius for the radial profile in units of the Einstein radius (default: 300)
            - n_radial_points: number of radial points to sample for the MGE fit (default: 200)
        """
        self.profile_list = profile_list
        self.mass_model = LensModel(profile_list)
        self.lens_analysis = LensProfileAnalysis(self.mass_model)
        if kwargs_mge is None:
            kwargs_mge = {}
        self.n_gauss = kwargs_mge.get("n_comp", 20)
        self.r_min = kwargs_mge.get("r_min", 1e-4)
        self.r_max = kwargs_mge.get("r_max", 3e2)
        self.n_rad = kwargs_mge.get("n_radial_points", 200)

    def radial_convergence(self, r, kwargs_list):
        """Convergence radial profile.

        :param r: projected radius in angular units
        :param kwargs_list: list of keyword arguments of lens model parameters matching
            the lens model classes
        :return: surface mass density at radius r (in angular units, modulo
            epsilon_crit)
        """
        pass

    def einstein_radius(self, kwargs_list):
        if (len(self.profile_list) == 1) and ("theta_E" in kwargs_list[0]):
            return kwargs_list[0]["theta_E"]
        else:
            kwargs_list = self._parse_kwargs(kwargs_list)
            if "center_x" not in kwargs_list[0]:
                kwargs_list[0]["center_x"] = 0.0
                kwargs_list[0]["center_y"] = 0.0
            return self.lens_analysis.effective_einstein_radius(
                kwargs_list,
            )

    def _parse_kwargs(self, kwargs_list):
        """Removes e1 and e2 kwargs if not present in the profile.

        :param kwargs_list: list of keyword arguments of mass profiles
        :return: parsed arguments.
        """
        kwargs_list_copy = deepcopy(kwargs_list)
        kwargs_list_new = []
        profiles = self.mass_model.lens_model.func_list
        for kwargs, profile in zip(kwargs_list_copy, profiles):
            if ("e1" in kwargs) and ("e1" not in profile.param_names):
                kwargs.pop("e1")
            elif ("e1" not in kwargs) and ("e1" in profile.param_names):
                kwargs["e1"] = 0.0
            if ("e2" in kwargs) and ("e2" not in profile.param_names):
                kwargs.pop("e2")
            elif ("e2" not in kwargs) and ("e2" in profile.param_names):
                kwargs["e2"] = 0.0
            kwargs_list_new.append(kwargs)
        return kwargs_list_new

    def mge_fit(
        self,
        kwargs_list,
        theta_E=None,
    ):
        pass


class MGELight:
    def __init__(self, profile_list, kwargs_mge=None):
        """Class to do the MGE fitting of the light profile, which is needed for the JAM
        modelling. It uses LightProfileAnalysis to obtain the radial surface brightness,
        and mgefit.mge_fit_1d for the MGE, which is more accurate than the one
        implemented in lenstronomy.

        :param profile_list: list of light profile names.
        :param kwargs_mge: dictionary with options for the MGE fitting:
            - n_comp: number of Gaussian components to fit (default: 20)
            - r_min: minimum radius for the radial profile in units of the effective radius (default: 1e-4)
            - r_max: maximum radius for the radial profile in units of the effective radius (default: 200)
            - n_radial_points: number of radial points to sample for the MGE fit (default: 200)
        """
        self.profile_list = profile_list
        self.light_model = LightModel(profile_list)
        self.light_analysis = LightProfileAnalysis(self.light_model)
        if kwargs_mge is None:
            kwargs_mge = {}
        self.n_gauss = kwargs_mge.get("n_comp", 20)
        self.r_min = kwargs_mge.get("r_min", 1e-4)
        self.r_max = kwargs_mge.get("r_max", 2e2)
        self.n_rad = kwargs_mge.get("n_radial_points", 200)

    def radial_surface_brightness(self, r, kwargs_list):
        pass

    def effective_radius(self, kwargs_list):
        """Half-light radius of the light profile, used to scale the radial range where
        the MGE is fitted."""
        pass

    def mge_fit(
        self,
        kwargs_list,
        r_eff=None,
    ):
        pass

    def _parse_kwargs(self, kwargs_list):
        """Removes e1 and e2 kwargs if not present in the profile.

        :param kwargs_list: list of keyword arguments of light profiles
        :return: parsed arguments.
        """
        kwargs_list_copy = deepcopy(kwargs_list)
        kwargs_list_new = []
        profiles = self.light_model.func_list
        for kwargs, profile in zip(kwargs_list_copy, profiles):
            if ("e1" in kwargs) and ("e1" not in profile.param_names):
                kwargs.pop("e1")
            elif ("e1" not in kwargs) and ("e1" in profile.param_names):
                kwargs["e1"] = 0.0
            if ("e2" in kwargs) and ("e2" not in profile.param_names):
                kwargs.pop("e2")
            elif ("e2" not in kwargs) and ("e2" in profile.param_names):
                kwargs["e2"] = 0.0
            kwargs_list_new.append(kwargs)
        return kwargs_list_new
