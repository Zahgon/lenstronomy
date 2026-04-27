from lenstronomy.SimulationAPI.model_api import ModelAPI
import lenstronomy.Util.data_util as data_util
import copy
import numpy as np


class MagAmpConversion(ModelAPI):
    """Class to convert astronomical magnitudes to lenstronomy amplitudes with given
    magnitude zero point."""

    def __init__(self, kwargs_model, magnitude_zero_point):
        """

        :param kwargs_model: model keyword arguments
        :type kwargs_model: dict
        :param magnitude_zero_point: magnitude zero point
        """
        ModelAPI.__init__(self, **kwargs_model)
        self._magnitude_zero_point = magnitude_zero_point

    def magnitude2amplitude(
        self, kwargs_lens_light_mag=None, kwargs_source_mag=None, kwargs_ps_mag=None
    ):
        """'magnitude' definition are in APPARENT magnitudes as observed on the sky, not
        intrinsic!

        :param kwargs_lens_light_mag: keyword argument list as for LightModel module
            except that 'amp' parameters are 'magnitude' parameters.
        :param kwargs_source_mag: keyword argument list as for LightModel module except
            that 'amp' parameters are 'magnitude' parameters.
        :param kwargs_ps_mag: keyword argument list as for PointSource module except
            that 'amp' parameters are 'magnitude' parameters.
        :return: value of the lenstronomy 'amp' parameter such that the total flux of
            the profile type results in this magnitude for all the light models. These
            keyword arguments conform with the lenstronomy LightModel syntax.
        """
        pass
