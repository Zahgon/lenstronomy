from lenstronomy.SimulationAPI.observation_api import SingleBand
from lenstronomy.Data.imaging_data import ImageData
import lenstronomy.Util.util as util
import numpy as np

__all__ = ["DataAPI"]


class DataAPI(SingleBand):
    """This class is a wrapper of the general description of data in SingleBand() to
    translate those quantities into configurations in the core lenstronomy Data modules
    to simulate images according to those quantities.

    This class is meant to be an example of a wrapper. More possibilities in terms of
    PSF and data type options are available. Have a look in the specific modules if you
    are interested in.
    """

    def __init__(self, numpix, kwargs_pixel_grid=None, **kwargs_single_band):
        """

        :param numpix: number of pixels per axis in the simulation to be modelled
        :param kwargs_pixel_grid: if None, uses default pixel grid option
            if defined, must contain keyword arguments PixelGrid() class
        :param kwargs_single_band: keyword arguments used to create instance of SingleBand class
        """
        self.numpix = numpix
        if kwargs_pixel_grid is not None:
            required_keys = ["ra_at_xy_0", "dec_at_xy_0", "transform_pix2angle"]
            if not all(k in kwargs_pixel_grid for k in required_keys):
                raise ValueError(
                    "Missing 1 or more required" + "kwargs_pixel_grid parameters"
                )
        self._kwargs_pixel_grid = kwargs_pixel_grid
        SingleBand.__init__(self, **kwargs_single_band)

    @property
    def data_class(self):
        """Creates a Data() instance of lenstronomy based on knowledge of the
        observation.

        :return: instance of Data() class
        """
        pass

    @property
    def kwargs_data(self):
        """

        :return: keyword arguments for ImageData class instance
        """
        pass
