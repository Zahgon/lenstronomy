__author__ = "sibirrer"

# this file contains a class to convert lensing and physical units

import numpy as np
import lenstronomy.Util.constants as const
from lenstronomy.Cosmo.background import Background
from lenstronomy.Cosmo.nfw_param import NFWParam
from lenstronomy.Cosmo.gnfw_param import GNFWParam
from lenstronomy.LensModel.Profiles.gnfw import GNFW

__all__ = ["LensCosmo"]


class LensCosmo(object):
    """Class to manage the physical units and distances present in a single plane lens
    with fixed input cosmology."""

    def __init__(self, z_lens, z_source, cosmo=None):
        """

        :param z_lens: redshift of lens
        :param z_source: redshift of source
        :param cosmo: ~astropy.cosmology instance
        """

        self.z_lens = z_lens
        self.z_source = z_source
        self.background = Background(cosmo=cosmo)
        self.nfw_param = NFWParam(cosmo=cosmo)
        self.gnfw_param = GNFWParam(cosmo=cosmo)

    @property
    def h(self):
        pass

    @property
    def dd(self):
        """

        :return: angular diameter distance to the deflector [Mpc]
        """
        pass

    @property
    def ds(self):
        """

        :return: angular diameter distance to the source [Mpc]
        """
        pass

    @property
    def dds(self):
        """

        :return: angular diameter distance from deflector to source [Mpc]
        """
        pass

    @property
    def ddt(self):
        """

        :return: time delay distance [Mpc]
        """
        return (1 + self.z_lens) * self.dd * self.ds / self.dds

    @property
    def sigma_crit(self):
        """Returns the critical projected lensing mass density in units of M_sun/Mpc^2.

        :return: critical projected lensing mass density
        """
        pass

    @property
    def sigma_crit_angle(self):
        """Returns the critical surface density in units of M_sun/arcsec^2 (in physical
        solar mass units) when provided a physical mass per physical Mpc^2.

        :return: critical projected mass density
        """
        pass

    def phys2arcsec_lens(self, phys):
        """Convert physical Mpc into arc seconds.

        :param phys: physical distance [Mpc]
        :return: angular diameter [arcsec]
        """
        pass

    def arcsec2phys_lens(self, arcsec):
        """Convert angular to physical quantities for lens plane.

        :param arcsec: angular size at lens plane [arcsec]
        :return: physical size at lens plane [Mpc]
        """
        pass

    def arcsec2phys_source(self, arcsec):
        """Convert angular to physical quantities for source plane.

        :param arcsec: angular size at source plane [arcsec]
        :return: physical size at source plane [Mpc]
        """
        pass

    def kappa2proj_mass(self, kappa):
        """Convert convergence to projected mass M_sun/Mpc^2.

        :param kappa: lensing convergence
        :return: projected mass [M_sun/Mpc^2]
        """
        pass

    def mass_in_theta_E(self, theta_E):
        """Mass within Einstein radius (area * epsilon crit) [M_sun]

        :param theta_E: Einstein radius [arcsec]
        :return: mass within Einstein radius [M_sun]
        """
        pass

    def mass_in_coin(self, theta_E):
        """

        :param theta_E: Einstein radius [arcsec]
        :return: mass in coin calculated in mean density of the universe
        """
        pass

    def time_delay_units(self, fermat_pot, kappa_ext=0):
        """

        :param fermat_pot: in units of arcsec^2 (e.g. Fermat potential)
        :param kappa_ext: unit-less external shear not accounted for in the Fermat potential
        :return: time delay in days
        """
        D_dt = self.ddt * (1.0 - kappa_ext) * const.Mpc  # eqn 7 in Suyu et al.
        return (
            D_dt / const.c * fermat_pot / const.day_s * const.arcsec**2
        )  # * self.arcsec2phys_lens(1.)**2

    def time_delay2fermat_pot(self, dt):
        """

        :param dt: time delay in units of days
        :return: Fermat potential in units arcsec**2 for a given cosmology
        """
        pass

    def nfw_angle2physical(self, Rs_angle, alpha_Rs):
        """Converts the angular parameters into the physical ones for an NFW profile.

        :param alpha_Rs: observed bending angle at the scale radius in units of arcsec
        :param Rs_angle: scale radius in units of arcsec
        :return: rho0 [Msun/Mpc^3], Rs [Mpc], c, r200 [Mpc], M200 [Msun]
        """
        pass

    def gnfw_angle2physical(self, Rs_angle, alpha_Rs, gamma_in):
        """Converts the angular parameters into the physical ones for a gNFW profile.

        :param alpha_Rs: observed bending angle at the scale radius in units of arcsec
        :param Rs_angle: scale radius in units of arcsec
        :param gamma_in: inner slope of the gNFW profile
        :return: rho0 [Msun/Mpc^3], Rs [Mpc], c, r200 [Mpc], M200 [Msun]
        """
        pass

    def nfw_physical2angle(self, M, c):
        """Converts the physical mass and concentration parameter of an NFW profile into
        the lensing quantities.

        :param M: mass enclosed 200 rho_crit in units of M_sun (physical units, meaning
            no little h)
        :param c: NFW concentration parameter (r200/r_s)
        :return: Rs_angle (angle at scale radius) (in units of arcsec), alpha_Rs
            (observed bending angle at the scale radius)
        """
        rho0, Rs, r200 = self.nfwParam_physical(M, c)
        Rs_angle = Rs / self.dd / const.arcsec  # Rs in arcsec
        alpha_Rs = rho0 * (4 * Rs**2 * (1 + np.log(1.0 / 2.0)))
        return Rs_angle, alpha_Rs / self.sigma_crit / self.dd / const.arcsec

    def gnfw_physical2angle(self, M, c, gamma_in):
        """Converts the physical mass and concentration parameter of a gNFW profile into
        the lensing quantities.

        :param M: mass enclosed 200 rho_crit in units of M_sun (physical units, meaning
            no little h)
        :param c: NFW concentration parameter (r200/r_s)
        :return: Rs_angle (angle at scale radius) (in units of arcsec), alpha_Rs
            (observed bending angle at the scale radius
        """
        pass

    def nfwParam_physical(self, M, c):
        """Returns the NFW parameters in physical units.

        :param M: physical mass in M_sun in definition m200
        :param c: concentration
        :return: rho0 [Msun/Mpc^3], Rs [Mpc], r200 [Mpc]
        """
        r200 = (
            self.nfw_param.r200_M(M * self.h, self.z_lens) / self.h
        )  # physical radius r200
        rho0 = (
            self.nfw_param.rho0_c(c, self.z_lens) * self.h**2
        )  # physical density in M_sun/Mpc**3
        Rs = r200 / c
        return rho0, Rs, r200

    def gnfwParam_physical(self, M, c, gamma_in):
        """Returns the gNFW parameters in physical units.

        :param M: physical mass in M_sun in definition m200
        :param c: concentration
        :return: rho0 [Msun/Mpc^3], Rs [Mpc], r200 [Mpc]
        """
        pass

    def nfw_M_theta_r200(self, M):
        """Returns r200 radius in angular units of arc seconds on the sky.

        :param M: physical mass in M_sun
        :return: angle (in arc seconds) of the r200 radius
        """
        r200 = (
            self.nfw_param.r200_M(M * self.h, self.z_lens) / self.h
        )  # physical radius r200
        theta_r200 = r200 / self.dd / const.arcsec
        return theta_r200

    def gnfw_M_theta_r200(self, M):
        """Returns r200 radius in angular units of arc seconds on the sky.

        :param M: physical mass in M_sun
        :return: angle (in arc seconds) of the r200 radius
        """
        pass

    def sis_theta_E2sigma_v(self, theta_E):
        """Converts the lensing Einstein radius into a physical velocity dispersion.

        :param theta_E: Einstein radius (in arcsec)
        :return: velocity dispersion in units (km/s)
        """
        pass

    def sis_sigma_v2theta_E(self, v_sigma):
        """Converts the velocity dispersion into an Einstein radius for a SIS profile.

        :param v_sigma: velocity dispersion (km/s)
        :return: theta_E (arcsec)
        """
        pass

    def hernquist_phys2angular(self, mass, rs):
        """Translates physical mass definitions of the Hernquist profile to the angular
        units used in the Hernquist lens profile of lenstronomy.

        'sigma0' is defined such that the deflection at projected RS leads to alpha =
        2./3 * Rs * sigma0

        :param mass: A spherical overdensity mass in M_sun corresponding to the mass
            definition mdef at redshift z
        :param rs: rs in units of physical Mpc
        :return: sigma0, Rs_angle
        """
        pass

    def hernquist_angular2phys(self, sigma0, rs_angle):
        """'sigma0' is defined such that the deflection at projected RS leads to alpha =
        2./3 * Rs * sigma0.

        :param sigma0: convergence normalization
        :param rs_angle: rs in angular units [arcseconds]
        :return: mass [M_sun], rs  [Mpc]
        """
        pass

    def uldm_angular2phys(self, kappa_0, theta_c):
        """Converts the anguar parameters entering the LensModel Uldm() (Ultra Light
        Dark Matter) class in physical masses, i.e. the total soliton mass and the mass
        of the particle.

        :param kappa_0: central convergence of profile
        :param theta_c: core radius (in arcseconds)
        :return: m_eV_log10, M_sol_log10, the log10 of the masses, m in eV and M in
            M_sun
        """
        pass

    def uldm_mphys2angular(self, m_log10, M_log10):
        """Converts physical ULDM mass in the ones, in angular units, that enter the
        LensModel Uldm() class.

        :param m_log10: exponent of ULDM mass in eV
        :param M_log10: exponent of soliton mass in M_sun
        :return: kappa_0, theta_c, the central convergence and core radius (in
            arcseconds)
        """
        pass

    def sersic_m_star2k_eff(self, m_star, R_sersic, n_sersic):
        """Translates a total stellar mass into 'k_eff', the convergence at 'R_sersic'
        (effective radius or half-light radius) for a Sersic profile.

        :param m_star: total stellar mass in physical Msun
        :param R_sersic: half-light radius in arc seconds
        :param n_sersic: Sersic index
        :return: k_eff
        """
        pass

    def vel_disp_dPIED_sigma0(self, vel_disp, Ra, Rs):
        """Sigma0 value in the convention of the lenstronomy pseudo_jaffe lens model.

        lenstronomy conventions:

        .. math::
            \\Sigma(R) = \\Sigma_0 \\frac{Ra Rs}{Rs-Ra}\\left(\\frac{1}{\\sqrt{Ra^2+R^2}} - \\frac{1}{\\sqrt{Rs^2+R^2}} \\right)

        with

        .. math::
            \\Sigma_0 = \\pi \\rho_0 \\frac{Ra Rs}{Rs + Ra}

        In the lensing parameterization,

        .. math::
            \\sigma_0 = \\frac{\\Sigma_0}{\\Sigma_{\\rm crit}}


        SIS profile:

        .. math::
            \\theta_{\\rm E, SIS} = 4\\pi  \\frac{D_{\\rm LS}}{D_{\\rm S}} \\left(\\frac{\\sigma_v}{c} \\right)^2

        .. math::
            \\kappa_{\\rm SIS} = \\frac{1}{2} \\frac{\\theta_E}{R}

        .. math::
            \\kappa_{\\rm dPIED} \\approx \\sigma_0 \\frac{R_s R_a}{R_s - R_a} \\left(\\sim \\frac{1}{R}  \\right))

        relation then between velocity dispersion and sigma0:

        .. math::
            \\sigma_v = c \\sqrt{\\sigma_0 \\frac{R_s R_a}{R_s - R_a} \\frac{D_{\\rm S}}{D_{\\rm LS}} \\frac{1}{2\\pi} }

        :param vel_disp: SIS equivalent velocity dispersion (km/s)
        :return: sigma0 value in the convention of the lenstronomy pseudo_jaffe lens model
        """
        pass

    def sersic_k_eff2m_star(self, k_eff, R_sersic, n_sersic):
        """Translates convergence at half-light radius to total integrated physical
        stellar mass for a Sersic profile.

        :param k_eff: lensing convergence at half-light radius
        :param R_sersic: half-light radius in arc seconds
        :param n_sersic: Sersic index
        :return: stellar mass in physical Msun
        """
        pass

    def beta_double_source_plane(self, z_lens, z_source_1, z_source_2):
        """Model prediction of ratio of scaled deflection angles.

        :param z_lens: lens redshift
        :param z_source_1: source_1 redshift
        :param z_source_2: source_2 redshift
        :param cosmo: ~astropy.cosmology instance
        :return: beta
        """
        return self.background.beta_double_source_plane(
            z_lens=z_lens, z_source_1=z_source_1, z_source_2=z_source_2
        )

    def theta_E_power_law_scaling(
        self,
        theta_E_convention,
        kappa_ext_convention,
        gamma_pl,
        z_lens,
        z_source_convention,
        z_source,
    ):
        """Maps Einstein radius of a power-law profile with external convergence to
        different source redshifts.

        :param theta_E_convention: Einstein radius for the lens when a source is at
            z_source_conventions coming from the main deflector (excluding external
            convergence)
        :param kappa_ext_convention: external convergence for z_source_convention
        :param gamma_pl: power-law slope of the deflector
        :param z_lens: lens redshift
        :param z_source_convention: source redshift for lens model conventions
        :param z_source: source redshift
        :return: Einstein radius for a source at redshift z_source
        """
        pass
