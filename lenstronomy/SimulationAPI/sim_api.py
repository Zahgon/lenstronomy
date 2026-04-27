from lenstronomy.SimulationAPI.data_api import DataAPI
from lenstronomy.SimulationAPI.model_api import ModelAPI
from lenstronomy.ImSim.image_model import ImageModel

import copy
import numpy as np

__all__ = ["SimAPI"]


class SimAPI(DataAPI, ModelAPI):
    """This class manages the model parameters in regard of the data specified in
    SingleBand.

    In particular, this API translates models specified in units of astronomical
    magnitudes into the amplitude parameters used in the LightModel module of
    lenstronomy. Optionally, this class can also handle inputs with cosmology dependent
    lensing quantities and translates them to the optical quantities being used in the
    lenstronomy LensModel module. All other model choices are equivalent to the ones
    provided by LightModel, LensModel, PointSource modules
    """

    def __init__(self, numpix, kwargs_single_band, kwargs_model):
        """

        :param numpix: number of pixels per axis
        :param kwargs_single_band: keyword arguments specifying the class instance of DataAPI
        :param kwargs_model: keyword arguments specifying the class instance of ModelAPI
        """
        DataAPI.__init__(self, numpix, **kwargs_single_band)
        ModelAPI.__init__(self, **kwargs_model)

    def image_model_class(self, kwargs_numerics=None):
        """

        :param kwargs_numerics: keyword arguments list of Numerics module
        :return: instance of the ImageModel class with all the specified configurations
        """
        pass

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
