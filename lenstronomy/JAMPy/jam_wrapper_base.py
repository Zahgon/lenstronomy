__author__ = "furcelay", "sibirrer"

from lenstronomy.GalKin.cosmo import Cosmo
from lenstronomy.GalKin.anisotropy import Anisotropy
from lenstronomy.Util.param_util import ellipticity2phi_q
import jampy as jam
import numpy as np

__all__ = ["JAMWrapperBase"]


class JAMWrapperBase(object):
    """Wrapper class to use jampy JAM functionality similar to lenstronomy's Galkin
    class.

    :param kwargs_model: keyword arguments describing the model components
    :param kwargs_cosmo: keyword arguments that define the cosmology in terms of the
        angular diameter distances involved
    """

    def __init__(
        self,
        kwargs_model,
        kwargs_cosmo,
    ):
        self.mass_profile_list = kwargs_model.get("mass_profile_list")
        self.light_profile_list = kwargs_model.get("light_profile_list")
        if (len(self.mass_profile_list) > 1) or (
            self.mass_profile_list[0]
            not in ["MULTI_GAUSSIAN", "MULTI_GAUSSIAN_ELLIPSE_KAPPA"]
        ):
            raise ValueError(
                "Jampy only support MULTI_GAUSSIAN(_ELLIPSE) mass profiles"
            )
        if (len(self.light_profile_list) > 1) or (
            self.light_profile_list[0]
            not in ["MULTI_GAUSSIAN", "MULTI_GAUSSIAN_ELLIPSE"]
        ):
            raise ValueError(
                "Jampy only support MULTI_GAUSSIAN(_ELLIPSE) light profiles"
            )
        anisotropy_model = kwargs_model.get("anisotropy_model")
        self._anisotropy = Anisotropy(anisotropy_model)
        self.cosmo = Cosmo(**kwargs_cosmo)

        self.symmetry = kwargs_model.get(
            "symmetry", "spherical"
        )  # 'spherical', 'axi_sph', 'axi_cyl'
        self.align = None
        self.axisymmetric = False
        if self.symmetry == "spherical":
            self.align = "sph"
            self.axisymmetric = False
        elif self.symmetry == "axi_sph":
            self.axisymmetric = True
            self.align = "sph"
        elif self.symmetry == "axi_cyl":
            self.axisymmetric = True
            self.align = "cyl"
        else:
            msg = (
                f"Invalid symmetry type '{self.symmetry}' for JAMWrapper, "
                f"options are 'spherical', 'axi_sph' or 'axi_cyl'."
            )
            raise ValueError(msg)

        self.cosmo = Cosmo(**kwargs_cosmo)

    def dispersion_points(
        self,
        x,
        y,
        kwargs_mass,
        kwargs_light,
        kwargs_anisotropy,
        inclination=90.0,
        convolved=False,
        psf_sigmas=0,
        psf_amplitudes=1,
        delta_pix=0,
        black_hole_mass=0,
        jam_kwargs=None,
    ):
        """Computes the LOS velocity dispersion at given points (not convolved).

        :param x: array of x positions where to compute the dispersion [arcsec]
        :param y: array of y positions where to compute the dispersion [arcsec]
        :param kwargs_mass: mass model parameters (following lenstronomy lens model
            conventions)
        :param kwargs_light: deflector light parameters (following lenstronomy light
            model conventions)
        :param kwargs_anisotropy: anisotropy parameters, may vary according to
            anisotropy type chosen.
        :param inclination: inclination angle of the system [degrees]
        :param convolved: bool, if True the PSF convolution is applied
        :param psf_sigmas: float or array with PSF gaussian sigmas [arcsec]
        :param psf_amplitudes: 1 or array with PSF amplitudes
        :param delta_pix: delta pix
        :param black_hole_mass: mass of the central SMBH [solar masses]
        :param jam_kwargs: keyword arguments for JAM call
        :return: array of LOS velocity dispersion at each (x,y) position [km/s]
        """
        pass

    def call_jampy(
        self,
        surf_lum,
        sigma_lum,
        surf_mass,
        sigma_mass,
        x,
        y=None,
        q_lum=None,
        q_mass=None,
        inclination=90.0,
        beta=None,
        sigma_psf=0.0,
        norm_psf=1.0,
        pix_size=0.0,
        black_hole_mass=0.0,
        jam_kwargs=None,
    ):
        pass

    def call_jampy_axi(
        self,
        surf_lum,
        sigma_lum,
        surf_mass,
        sigma_mass,
        x,
        y,
        q_lum=None,
        q_mass=None,
        inclination=90.0,
        beta=None,
        sigma_psf=0.0,
        norm_psf=1.0,
        pix_size=0.0,
        black_hole_mass=0.0,
        jam_kwargs=None,
    ):
        pass

    def call_jampy_sph(
        self,
        surf_lum,
        sigma_lum,
        surf_mass,
        sigma_mass,
        r,
        beta=None,
        sigma_psf=0.0,
        norm_psf=1.0,
        pix_size=0.0,
        black_hole_mass=0.0,
        jam_kwargs=None,
    ):
        pass

    @staticmethod
    def _extract_center(kwargs):
        # assumes that the center parameters are the same for all components
        pass

    @staticmethod
    def _extract_ellipticity(kwargs):
        # assumes that the ellipticity parameters are the same for all components
        pass

    @staticmethod
    def _rotate_grid(x_grid, y_grid, phi):
        """Rotate the grid according to the ellipticity parameters.

        :param x_grid: x grid
        :param y_grid: y grid
        :param phi: angle in radians
        :return: x_rotated, y_rotated
        """
        pass

    def _shift_and_rotate(self, x, y, kwargs):
        pass
