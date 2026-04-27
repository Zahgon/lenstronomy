__author__ = "sibirrer"

import numpy as np
import copy
from lenstronomy.GalKin.galkin import Galkin
from lenstronomy.GalKin.galkin_shells import GalkinShells
from lenstronomy.JAMPy.jam_wrapper import JAMWrapper
from lenstronomy.JAMPy.mge import MGEMass, MGELight
from lenstronomy.Cosmo.lens_cosmo import LensCosmo
from lenstronomy.Util import class_creator
from lenstronomy.Analysis.lens_profile import LensProfileAnalysis
from lenstronomy.Analysis.light_profile import LightProfileAnalysis
from copy import deepcopy

__all__ = ["KinematicsAPI"]


class KinematicsAPI(object):
    """This class contains routines to compute time delays, magnification ratios, line
    of sight velocity dispersions etc for a given lens model."""

    def __init__(
        self,
        z_lens,
        z_source,
        kwargs_model,
        kwargs_aperture,
        kwargs_seeing,
        anisotropy_model,
        cosmo=None,
        lens_model_kinematics_bool=None,
        light_model_kinematics_bool=None,
        multi_observations=False,
        multi_light_profile=False,
        kwargs_numerics_galkin=None,
        analytic_kinematics=False,
        Hernquist_approx=False,  # TODO: revise if this is still needed
        MGE_light=None,
        MGE_mass=None,
        kwargs_mge_light=None,
        kwargs_mge_mass=None,
        sampling_number=1000,
        num_kin_sampling=1000,
        num_psf_sampling=100,
        kinematics_backend="jampy",
        axial_symmetry="spherical",
    ):
        """Initialize the class with the lens model and cosmology.

        :param z_lens: redshift of lens
        :param z_source: redshift of source
        :param kwargs_model: model keyword arguments, needs 'lens_model_list',
            'lens_light_model_list'
        :param kwargs_aperture: spectroscopic aperture keyword arguments, see
            lenstronomy.Galkin.aperture for options
        :param kwargs_seeing: seeing condition of spectroscopic observation, corresponds
            to kwargs_psf in the GalKin module specified in lenstronomy.GalKin.psf
        :param cosmo: ~astropy.cosmology instance, if None then will be set to the
            default cosmology
        :param lens_model_kinematics_bool: bool list of length of the lens model. Only
            takes a subset of all the models as part of the kinematics computation (
            can be used to ignore substructure, shear etc. that do not describe the
            main deflector potential
        :param light_model_kinematics_bool: bool list of length of the light model. Only
            takes a subset of all the models as part of the kinematics computation (can
            be used to ignore light components that do not describe the main deflector)
        :param multi_observations: bool, if True uses multi-observation to predict a set
            of different observations with the GalkinMultiObservation() class.
            kwargs_aperture and kwargs_seeing require to be lists of the individual
            observations.
        :param multi_light_profile: bool, if True (and if multi_observation=True) then treats the light profile input
            as a list for each individual observation condition.
        :param anisotropy_model: type of stellar anisotropy model. See details in
            MamonLokasAnisotropy() class of lenstronomy.GalKin.anisotropy
        :param analytic_kinematics: boolean, if True, used the analytic JAM modeling for
            a power-law profile on top of a Hernquist light profile
            ATTENTION: This may not be accurate for your specific problem!
        :param Hernquist_approx: bool, if True, uses a Hernquist light profile matched
            to the half light radius of the deflector light profile to compute the
            kinematics
        :param MGE_light: bool, if true performs the MGE for the light distribution
            defaults to False for Galkin and True for Jampy
        :param MGE_mass: bool, if true performs the MGE for the mass distribution
            defaults to False for Galkin and True for Jampy
        :param kwargs_numerics_galkin: numerical settings for the integrated
            line-of-sight velocity dispersion
        :param kwargs_mge_mass: keyword arguments that go into the MGE decomposition
            routine
            - n_gauss: number of Gaussian components to fit (default: 20)
            - r_min: minimum radius for the radial profile in units of the Einstein radius (default: 1e-4)
            - r_max: maximum radius for the radial profile in units of the Einstein radius (default: 300)
            - n_radial_points: number of radial points to sample for the MGE fit (default: 200)
        :param kwargs_mge_light: keyword arguments that go into the MGE decomposition
            routine
            - n_gauss: number of Gaussian components to fit (default: 20)
            - r_min: minimum radius for the radial profile in units of the effective radius (default: 1e-4)
            - r_max: maximum radius for the radial profile in units of the effective radius (default: 200)
            - n_radial_points: number of radial points to sample for the MGE fit (default: 200)
        :param sampling_number: int, number of spectral rendering to compute the
            light weighted integrated LOS dispersion within the aperture. This
            keyword should be chosen high enough to result in converged results
            within the tolerance.
        :param num_kin_sampling: number of kinematic renderings on a total IFU
        :param num_psf_sampling: number of PSF displacements for each kinematic
            rendering on the IFU
        :param kinematics_backend: str, either 'jampy' or 'galkin',
            sets the backend to compute the kinematics.
        :param axial_symmetry: str, either 'spherical', 'axi_sph' or 'axi_cyl'
            axial symmetry for jampy.
        """
        self.z_d = z_lens
        self.z_s = z_source
        # put it in list of apertures and seeing conditions
        if multi_observations is False:
            self._kwargs_aperture_kin = [kwargs_aperture]
            self._kwargs_psf_kin = [kwargs_seeing]
        else:
            self._kwargs_aperture_kin = kwargs_aperture
            self._kwargs_psf_kin = kwargs_seeing
        self.lensCosmo = LensCosmo(z_lens, z_source, cosmo=cosmo)
        (
            self.LensModel,
            self.SourceModel,
            self.LensLightModel,
            self.PointSource,
            extinction_class,
        ) = class_creator.create_class_instances(all_models=True, **kwargs_model)
        self._lensLightProfile = LightProfileAnalysis(light_model=self.LensLightModel)
        self._lensMassProfile = LensProfileAnalysis(lens_model=self.LensModel)
        self._lens_light_model_list = self.LensLightModel.profile_type_list
        self._lens_model_list = self.LensModel.lens_model_list
        self._kwargs_cosmo = {
            "d_d": self.lensCosmo.dd,
            "d_s": self.lensCosmo.ds,
            "d_ds": self.lensCosmo.dds,
        }
        self._lens_model_kinematics_bool = lens_model_kinematics_bool
        self._light_model_kinematics_bool = light_model_kinematics_bool
        self._sampling_number = sampling_number
        self._num_kin_sampling = num_kin_sampling
        self._num_psf_sampling = num_psf_sampling

        if kinematics_backend == "jampy":
            if MGE_mass is None:
                MGE_mass = True
            elif MGE_mass is False:
                raise ValueError("MGE_mass must be True for the jampy backend")
            # true if the light profile is already multi-gaussian
            multi_gauss_light_profile = (len(self._lens_light_model_list) == 1) and (
                self._lens_light_model_list[0]
                in ["MULTI_GAUSSIAN", "MULTI_GAUSSIAN_ELLIPSE"]
            )
            # must use MGE, either through MGE decomposition or provided as a profile
            if MGE_light is None:
                MGE_light = True
            elif (MGE_light is False) and (multi_gauss_light_profile is False):
                raise ValueError("MGE_light must be True for the jampy backend")
        elif kinematics_backend == "galkin":
            if MGE_light is None:
                MGE_light = False
            if MGE_mass is None:
                MGE_mass = False
        else:
            raise ValueError('backend must be either "jampy" or "galkin"')

        if axial_symmetry in ["axi_sph", "axi_cyl"]:
            if kinematics_backend != "jampy":
                raise ValueError(
                    "Only the JamPy backend is currently supported for axisymmetric JAM models."
                )
        if axial_symmetry not in ["spherical", "axi_sph", "axi_cyl"]:
            raise ValueError(f"Axial symmetry option {axial_symmetry} not recognized.")
        if analytic_kinematics and (kinematics_backend == "jampy"):
            raise ValueError(
                "Analytic kinematics not supported with the jampy backend."
            )
        if Hernquist_approx and MGE_light:
            raise ValueError(
                "Hernquist approximation and MGE light cannot be used at the same time."
            )
        self.kinematics_backend = kinematics_backend
        self.axial_symmetry = axial_symmetry

        self._kwargs_mge_mass = kwargs_mge_mass
        self._kwargs_mge_light = kwargs_mge_light
        self._kwargs_numerics_kin = kwargs_numerics_galkin
        self._anisotropy_model = anisotropy_model
        self._analytic_kinematics = analytic_kinematics
        self._Hernquist_approx = Hernquist_approx
        self._MGE_light = MGE_light
        self._MGE_mass = MGE_mass
        self._multi_observations = multi_observations
        self._multi_light_profile = multi_light_profile

    def velocity_dispersion(
        self,
        kwargs_lens,
        kwargs_lens_light,
        kwargs_anisotropy,
        r_eff=None,
        theta_E=None,
        gamma=None,
        kappa_ext=0,
        inclination=90.0,
    ):
        """API for both, analytic and numerical JAM to compute the velocity dispersion
        [km/s] This routine uses the jam_model_setting() routine for the Galkin/Jampy
        configurations (see there what options and input is relevant.

        :param kwargs_lens: lens model keyword arguments
        :param kwargs_lens_light: lens light model keyword arguments
        :param kwargs_anisotropy: stellar anisotropy keyword arguments
        :param r_eff: projected half-light radius of the stellar light associated with
            the deflector galaxy, optional, if set to None will be computed in this
            function with default settings that may not be accurate.
        :param theta_E: Einstein radius (optional)
        :param gamma: power-law slope (optional)
        :param kappa_ext: external convergence (optional)
        :param inclination: inclination angle of the galaxy in degrees for axisymmetric
            deprojection
        :return: velocity dispersion [km/s]
        """
        pass

    def velocity_dispersion_map(
        self,
        kwargs_lens,
        kwargs_lens_light,
        kwargs_anisotropy,
        r_eff=None,
        theta_E=None,
        gamma=None,
        kappa_ext=0,
        inclination=90.0,
        supersampling_factor=None,
        voronoi_bins=None,
    ):
        """API for both, analytic and numerical JAM to compute the velocity dispersion
        map with IFU data or multiple apertures [km/s]

        :param kwargs_lens: lens model keyword arguments
        :param kwargs_lens_light: lens light model keyword arguments
        :param kwargs_anisotropy: stellar anisotropy keyword arguments
        :param r_eff: projected half-light radius of the stellar light associated with
            the deflector galaxy, optional, if set to None will be computed in this
            function with default settings that may not be accurate.
        :param theta_E: circularized Einstein radius, optional, if not provided will
            either be computed in this function with default settings or not required
        :param gamma: power-law slope at the Einstein radius, optional
        :param kappa_ext: external convergence
        :param inclination: inclination angle of the galaxy in degrees
            for axisymmetric deprojection
        :param supersampling_factor: supersampling factor for 2D integration grid
        :param voronoi_bins: mapping of the voronoi bins, -1 values for pixels not
            binned
        :return: velocity dispersion map in specified bins or grid in `kwargs_aperture`,
            in [km/s] unit
        """
        pass

    def velocity_dispersion_analytical(self, theta_E, gamma, r_eff, r_ani, kappa_ext=0):
        """Computes the LOS velocity dispersion of the lens within a slit of size R_slit
        x dR_slit and seeing psf_fwhm. The assumptions are a Hernquist light profile and
        the spherical power-law lens model at the first position and an Osipkov and
        Merritt ('OM') stellar anisotropy distribution.

        Further information can be found in the AnalyticKinematics() class.

        :param theta_E: Einstein radius
        :param gamma: power-low slope of the mass profile (=2 corresponds to isothermal)
        :param r_ani: anisotropy radius in units of angles
        :param r_eff: projected half-light radius
        :param kappa_ext: external convergence not accounted in the lens models
        :return: velocity dispersion in units [km/s]
        """
        pass

    def jam_model_settings(
        self, kwargs_lens, kwargs_lens_light, r_eff=None, theta_E=None, gamma=None
    ):
        """

        :param kwargs_lens: lens model keyword argument list
        :param kwargs_lens_light: deflector light keyword argument list
        :param r_eff: half-light radius (optional)
        :param theta_E: Einstein radius (optional)
        :param gamma: local power-law slope at the Einstein radius (optional)
        :return: Galkin() instance and mass and light profiles configured for the Galkin
            module
        """
        pass

    def _copy_centers(self, kwargs_1, kwargs_2):
        """Fills the centers of the kwargs_1 with the centers of kwargs_2.

        :param kwargs_1: target
        :param kwargs_2: source
        :return: kwargs_1 with filled centers
        """
        pass

    def kinematic_lens_profiles(
        self,
        kwargs_lens,
        MGE_fit=False,
        model_kinematics_bool=None,
        theta_E=None,
        gamma=None,
        kwargs_mge=None,
        analytic_kinematics=False,
    ):
        """Translates the lenstronomy lens and mass profiles into a (sub) set of
        profiles that are compatible with the GalKin module to compute the kinematics
        thereof. The requirement is that the profiles are centered at (0, 0) and that
        for all profile types there exists a 3d de-projected analytical representation.

        :param kwargs_lens: lens model parameters
        :param MGE_fit: bool, if true performs the MGE for the mass distribution
        :param model_kinematics_bool: bool list of length of the lens model. Only takes
            a subset of all the models as part of the kinematics computation (can be
            used to ignore substructure, shear etc that do not describe the main
            deflector potential
        :param theta_E: (optional float) estimate of the Einstein radius. If present,
            does not numerically compute this quantity in this routine numerically
        :param gamma: local power-law slope at the Einstein radius (optional)
        :param kwargs_mge: keyword arguments that go into the MGE decomposition routine
        :param analytic_kinematics: bool, if True, solves the Jeans equation
            analytically for the power-law mass profile with Hernquist light profile
        :return: mass_profile_list, keyword argument list
        """
        pass

    def kinematic_light_profile(
        self,
        kwargs_lens_light,
        r_eff=None,
        MGE_fit=False,
        model_kinematics_bool=None,
        Hernquist_approx=False,
        kwargs_mge=None,
        analytic_kinematics=False,
    ):
        """Setting up of the light profile to compute the kinematics in the GalKin
        module. The requirement is that the profiles are centered at (0, 0) and that for
        all profile types there exists a 3d de-projected analytical representation.

        :param kwargs_lens_light: deflector light model keyword argument list
        :param r_eff: (optional float, else=None) Pre-calculated projected half-light
            radius of the deflector profile. If not provided, numerical calculation is
            done in this routine if required.
        :param MGE_fit: boolean, if True performs a Multi-Gaussian expansion of the
            radial light profile and returns this solution.
        :param model_kinematics_bool: list of booleans to indicate a subset of light
            profiles to be part of the physical deflector light.
        :param Hernquist_approx: boolean, if True replaces the actual light profile(s)
            with a Hernquist model with matched half-light radius.
        :param kwargs_mge: keyword arguments that go into the MGE decomposition routine
        :param analytic_kinematics: bool, if True, solves the Jeans equation
            analytically for the power-law mass profile with Hernquist light profile and
            adjust the settings accordingly
        :return: deflector type list, keyword arguments list
        """
        pass

    def kinematics_modeling_settings(
        self,
        anisotropy_model,
        kwargs_numerics_galkin=None,
        analytic_kinematics=False,
        Hernquist_approx=False,
        MGE_light=False,
        MGE_mass=False,
        kwargs_mge_light=None,
        kwargs_mge_mass=None,
        sampling_number=1000,
        num_kin_sampling=1000,
        num_psf_sampling=100,
    ):
        """Modify the settings for the kinematic modeling.

        :param anisotropy_model: type of stellar anisotropy model. See details in
            MamonLokasAnisotropy() class of lenstronomy.GalKin.anisotropy
        :param analytic_kinematics: boolean, if True, used the analytic JAM modeling for
            a power-law profile on top of a Hernquist light profile
            ATTENTION: This may not be accurate for your specific problem!
        :param Hernquist_approx: bool, if True, uses a Hernquist light profile matched
            to the half light radius of the deflector light profile to compute the kinematics
        :param MGE_light: bool, if true performs the MGE for the light distribution
        :param MGE_mass: bool, if true performs the MGE for the mass distribution
        :param kwargs_numerics_galkin: numerical settings for the integrated
            line-of-sight velocity dispersion
        :param kwargs_mge_mass: keyword arguments that go into the MGE decomposition
            routine
            - n_gauss: number of Gaussian components to fit (default: 20)
            - r_min: minimum radius for the radial profile in units of the Einstein radius (default: 1e-4)
            - r_max: maximum radius for the radial profile in units of the Einstein radius (default: 300)
            - n_radial_points: number of radial points to sample for the MGE fit (default: 200)
        :param kwargs_mge_light: keyword arguments that go into the MGE decomposition
            routine
            - n_gauss: number of Gaussian components to fit (default: 20)
            - r_min: minimum radius for the radial profile in units of the effective radius (default: 1e-4)
            - r_max: maximum radius for the radial profile in units of the effective radius (default: 200)
            - n_radial_points: number of radial points to sample for the MGE fit (default: 200)
        :param sampling_number: number of spectral rendering on a single slit
        :param num_kin_sampling: number of kinematic renderings on a total IFU
        :param num_psf_sampling: number of PSF displacements for each kinematic
            rendering on the IFU
        :return: updated settings
        """
        pass

    @staticmethod
    def transform_kappa_ext(sigma_v, kappa_ext=0):
        """

        :param sigma_v: velocity dispersion estimate of the lensing deflector without
            considering external convergence
        :param kappa_ext: external convergence to be used in the mass-sheet degeneracy
        :return: transformed velocity dispersion
        """
        pass

    def _setup_light_parameters(
        self, kwargs_lens_light, model_kinematics_bool, r_eff, kwargs_mge, MGE_fit
    ):
        pass
