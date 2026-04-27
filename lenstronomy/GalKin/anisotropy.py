import numpy as np
import scipy.special as special
from lenstronomy.GalKin import velocity_util
from scipy.interpolate import interp1d

from lenstronomy.Util.package_util import exporter

export, __all__ = exporter()


@export
class Anisotropy(object):
    """
    class that handles the kinematic anisotropy
    sources: Mamon & Lokas 2005
    https://arxiv.org/pdf/astro-ph/0405491.pdf

    Agnello et al. 2014
    https://arxiv.org/pdf/1401.4462.pdf
    """

    def __init__(self, anisotropy_type):
        """

        :param anisotropy_type: string, anisotropy model type
        """
        self._type = anisotropy_type
        if self._type == "const":
            self._model = Const()
        elif self._type == "radial":
            self._model = Radial()
        elif self._type == "isotropic":
            self._model = Isotropic()
        elif self._type == "OM":
            self._model = OsipkovMerritt()
        elif self._type == "GOM":
            self._model = GeneralizedOM()
        elif self._type == "Colin":
            self._model = Colin()
        elif self._type == "logistic":
            self._model = Logistic()
        else:
            raise ValueError("anisotropy type %s not supported!" % self._type)

    def beta_r(self, r, **kwargs):
        """Returns the anisotropy parameter at a given radius.

        :param r: 3d radius
        :param kwargs: parameters of the specified anisotropy model
        :return: beta(r)
        """
        pass

    def K(self, r, R, **kwargs):
        """Equation A16 im Mamon & Lokas for Osipkov&Merrit anisotropy.

        :param r: 3d radius
        :param R: projected 2d radius
        :param kwargs: parameters of the specified anisotropy model
        :return: K(r, R)
        """
        pass

    def anisotropy_solution(self, r, **kwargs):
        """The solution to d ln(f)/ d ln(r) = 2 beta(r)

        :param r: 3d radius
        :param kwargs: parameters of the specified anisotropy model
        :return: f(r)
        """
        pass

    def delete_anisotropy_cache(self):
        """Deletes cached interpolations for a fixed anisotropy model.

        :return: None
        """
        pass

    def jampy_params(self, kwargs):
        pass

    @property
    def type(self):
        pass

    @property
    def use_logistic(self):
        pass


@export
class Const(object):
    """Constant anisotropy model class See Mamon & Lokas 2005 for details."""

    def __init__(self):
        self.use_logistic = False
        self._logistic_kwargs = {}

    @staticmethod
    def K(r, R, beta):
        """Equation A16 im Mamon & Lokas for constant anisotropy.

        :param r: 3d radius
        :param R: projected 2d radius
        :param beta: anisotropy, float >-0.5
        :return: K(r, R, beta)
        """
        pass

    @staticmethod
    def beta_r(r, beta):
        """Anisotropy as a function of radius.

        :param r: 3d radius
        :param beta: anisotropy
        :return: beta
        """
        pass

    def anisotropy_solution(self, r, **kwargs):
        """The solution to d ln(f)/ d ln(r) = 2 beta(r)

        :param r: 3d radius
        :param kwargs: parameters of the specified anisotropy model
        :return: f(r)
        """
        raise ValueError("routine not supported yet for constant anisotropy model!")

    @staticmethod
    def jampy_params(beta):
        pass


@export
class Isotropic(object):
    """Class for isotropic (beta=0) stellar orbits See Mamon & Lokas 2005 for
    details."""

    def __init__(self):
        self.use_logistic = False
        self._logistic_kwargs = {}

    @staticmethod
    def K(r, R):
        """Equation A16 im Mamon & Lokas for constant anisotropy.

        :param r: 3d radius
        :param R: projected 2d radius
        :return: K(r, R)
        """
        pass

    @staticmethod
    def beta_r(r):
        """Anisotropy as a function of radius.

        :param r: 3d radius
        :return: beta
        """
        pass

    @staticmethod
    def anisotropy_solution(r, **kwargs):
        """The solution to d ln(f)/ d ln(r) = 2 beta(r) See e.g. A3 in Mamon & Lokas.

        :param r: 3d radius
        :param kwargs: parameters of the specified anisotropy model
        :return: f(r)
        """
        pass

    @staticmethod
    def jampy_params():
        pass


@export
class Radial(object):
    """Class for radial (beta=1) stellar orbits See Mamon & Lokas 2005 for details."""

    def __init__(self):
        self.use_logistic = False
        self._logistic_kwargs = {}

    @staticmethod
    def K(r, R):
        """Equation A16 im Mamon & Lokas for constant anisotropy.

        :param r: 3d radius
        :param R: projected 2d radius
        :return: K(r, R)
        """
        pass

    @staticmethod
    def beta_r(r):
        """Anisotropy as a function of radius.

        :param r: 3d radius
        :return: beta
        """
        pass

    @staticmethod
    def anisotropy_solution(r):
        """The solution to d ln(f)/ d ln(r) = 2 beta(r) See e.g. A4 in Mamon & Lokas.

        :param r: 3d radius
        :return: f(r)
        """
        pass

    @staticmethod
    def jampy_params():
        pass


@export
class OsipkovMerritt(object):
    """Class for Osipkov&Merrit stellar orbits See Mamon & Lokas 2005 for details."""

    def __init__(self):
        self.use_logistic = True
        self._logistic_kwargs = {"beta_0": 0.0, "beta_inf": 1.0, "alpha": 2.0}

    @staticmethod
    def K(r, R, r_ani):
        """Equation A16 im Mamon & Lokas 2005 for Osipkov&Merrit anisotropy.

        :param r: 3d radius
        :param R: projected 2d radius
        :param r_ani: anisotropy radius
        :return: K(r, R)
        """
        pass

    @staticmethod
    def beta_r(r, r_ani):
        """Anisotropy as a function of radius.

        :param r: 3d radius
        :param r_ani: anisotropy radius
        :return: beta
        """
        pass

    @staticmethod
    def anisotropy_solution(r, r_ani):
        """The solution to d ln(f)/ d ln(r) = 2 beta(r) See e.g. A5 in Mamon & Lokas.

        :param r: 3d radius
        :param r_ani: anisotropy radius
        :return: f(r)
        """
        pass

    def jampy_params(self, r_ani):
        pass


@export
class GeneralizedOM(object):
    """Generalized Osipkov&Merrit profile.

    see Agnello et al. 2014 https://arxiv.org/pdf/1401.4462.pdf
    b(r) = beta_inf * r^2 / (r^2 + r_ani^2)
    """

    def __init__(self):
        self._z_interp = np.append(-np.flip(np.logspace(-1, 3, 200) ** 2), 0)
        # self._z_interp = -np.linspace(-200, 0, 200)**2  # z = (R**2 - r**2) / (r_ani**2 + R**2)
        self.use_logistic = True
        self._logistic_kwargs = {"beta_0": 0.0, "alpha": 2.0}

    @staticmethod
    def beta_r(r, r_ani, beta_inf):
        """Anisotropy as a function of radius.

        :param r: 3d radius
        :param r_ani: anisotropy radius
        :param beta_inf: anisotropy at infinity
        :return: beta
        """
        pass

    def K(self, r, R, r_ani, beta_inf):
        """
        equation19 in Agnello et al. 2014 for k_beta(R, r) such that
        K(R, r) = (sqrt(r^2 - R^2) + k_beta(R, r)) / r

        :param r: 3d radius
        :param R: projected 2d radius
        :param r_ani: anisotropy radius
        :param beta_inf: anisotropy at infinity
        :return: K(r, R)
        """
        pass

    @staticmethod
    def anisotropy_solution(r, r_ani, beta_inf):
        """The solution to d ln(f)/ d ln(r) = 2 beta(r) See e.g. A5 in Mamon & Lokas
        with a scaling (nominator of Agnello et al. 2014 Equation (12)

        :param r: 3d radius
        :param r_ani: anisotropy radius
        :param beta_inf: anisotropy at infinity
        :return: f(r)
        """
        pass

    def delete_cache(self):
        """Deletes the interpolation function of the hypergeometic function for a
        specific beta_inf.

        :return: deleted self variables
        """
        pass

    def _k_beta(self, r, R, r_ani, beta_inf):
        """
        equation19 in Agnello et al. 2014 for k_beta(R, r) such that
        K(R, r) = (sqrt(r^2 - R^2) + k_beta(R, r)) / r

        :param r: 3d radius
        :param R: projected 2d radius
        :param r_ani: anisotropy radius
        :param beta_inf: anisotropy at infinity
        :return: k_beta(r, R)
        """
        pass

    def _F_12(self, z, beta_inf):
        """

        :param z: (R**2 - r**2) / (r_ani**2 + R**2)
        :param beta_inf: anisotropy at infinity
        :return: _F(1/2, z, beta_inf)
        """
        pass

    def _F_32(self, z, beta_inf):
        """

        :param z: (R**2 - r**2) / (r_ani**2 + R**2)
        :param beta_inf: anisotropy at infinity
        :return: _F(3/2, z, beta_inf)
        """
        pass

    @staticmethod
    def _j_beta(r, s, r_ani, beta_inf):
        """Equation (12) in Agnello et al. 2014.

        :param r:
        :param s:
        :param r_ani: :param beta_inf
        :return:
        """
        pass

    @staticmethod
    def _F(a, z, beta_inf):
        """The hypergeometric function 2F1 (a, 1 +beta_inf, a + 1, z)

        :param a:
        :param z:
        :return:
        """
        if isinstance(z, int) or isinstance(z, float):
            return velocity_util.hyp_2F1(a=a, b=1 + beta_inf, c=a + 1, z=z)
        else:
            _F_array = []
            for z_i in z:
                _F_array.append(
                    velocity_util.hyp_2F1(a=a, b=1 + beta_inf, c=a + 1, z=z_i)
                )
            return np.array(_F_array, dtype=float)

    def jampy_params(self, r_ani, beta_inf):
        pass


@export
class Colin(object):
    """Class for stellar orbits anisotropy parameter based on Colin et al.

    (2000) See Mamon & Lokas 2005 for details
    """

    def __init__(self):
        self.use_logistic = True
        self._logistic_kwargs = {"beta_0": 0.0, "beta_inf": 0.5, "alpha": 1.0}

    @staticmethod
    def K(r, R, r_ani):
        """Equation A16 im Mamon & Lokas for Osipkov&Merrit anisotropy.

        :param r: 3d radius
        :param R: projected 2d radius
        :param r_ani: anisotropy radius
        :return: K(r, R)
        """
        pass

    @staticmethod
    def beta_r(r, r_ani):
        """Anisotropy as a function of radius.

        :param r: 3d radius
        :param r_ani: anisotropy radius
        :return: beta
        """
        pass

    def jampy_params(self, r_ani):
        pass


class Logistic(object):

    def __init__(self):
        self.use_logistic = True
        self._logistic_kwargs = {}

    def beta_r(self, r, r_ani, beta_0, beta_inf, alpha):
        """Anisotropy as a function of radius.

        beta(r) = beta_0 + (beta_inf - beta_0)/[1 + (r_a/r)^alpha]

        :param r: 3d radius
        :param r_ani: anisotropy radius
        :param beta_0: beta at r = 0
        :param beta_inf: beta at r -> infinity
        :param alpha: radius exponent
        :return: beta
        """
        pass

    def K(self, r, R, r_ani, beta_0, beta_inf, alpha):
        raise NotImplementedError("K(r) is not implemented for Logistic anisotropy.")

    def anisotropy_solution(self, r, r_ani, beta_0, beta_inf, alpha):
        raise NotImplementedError(
            "anisotropy_solution(r) is not implemented for Logistic anisotropy."
        )

    @staticmethod
    def jampy_params(r_ani, beta_0, beta_inf, alpha):
        pass


def _logistic_function_params(beta_0, beta_inf, r_ani, alpha):
    """Return the logistic function parameters for Jampy beta(r) format.

    beta(r) = beta_0 + (beta_inf - beta_0)/[1 + (r_a/r)^alpha]

    :param beta_0: float, central anisotropy value (beta at r=0)
    :param beta_inf: float, asymptotic anisotropy value (beta at r
    :param r_ani: float, anisotropy radius (scale of transition)
    :param alpha: float, slope of the transition
    :return: list
    """
    pass
