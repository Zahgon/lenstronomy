from lenstronomy.Analysis.image_reconstruction import MultiBandImageReconstruction
from lenstronomy.Data.pixel_grid import PixelGrid
from lenstronomy.Data.imaging_data import ImageData
from lenstronomy.ImSim.image_model import ImageModel
from lenstronomy.Util import util
import numpy as np
import numpy.testing as npt

import copy


class MultiPatchReconstruction(MultiBandImageReconstruction):
    """This class illustrates the model of disconnected multi-patch modeling with
    'joint-linear' option in one single array."""

    def __init__(
        self,
        multi_band_list,
        kwargs_model,
        kwargs_params,
        multi_band_type="joint-linear",
        kwargs_likelihood=None,
        kwargs_pixel_grid=None,
        verbose=True,
    ):
        """

        :param multi_band_list: list of imaging data configuration [[kwargs_data, kwargs_psf, kwargs_numerics], [...]]
        :param kwargs_model: model keyword argument list
        :param kwargs_params: keyword arguments of the model parameters, same as output of FittingSequence() 'kwargs_result'
        :param multi_band_type: string, option when having multiple imaging data sets modelled simultaneously. Options are:
            - 'multi-linear': linear amplitudes are inferred on single data set
            - 'linear-joint': linear amplitudes ae jointly inferred
            - 'single-band': single band
        :param kwargs_likelihood: likelihood keyword arguments as supported by the Likelihood() class
        :param kwargs_pixel_grid: keyword argument of PixelGrid() class. This is optional and overwrites a minimal grid
         Attention for consistent pixel grid definitions!
        :param verbose: if True (default), computes and prints the total log-likelihood.
         This can de-activated for speedup purposes (does not run linear inversion again), and reduces the number of prints.
        """
        self._multi_band_list = multi_band_list
        if not multi_band_type == "joint-linear":
            raise ValueError(
                'MultiPatchPlot only works with multi_band_type="joint_linear". '
                "Setting choice was %s. " % multi_band_type
            )
        MultiBandImageReconstruction.__init__(
            self,
            multi_band_list,
            kwargs_model,
            kwargs_params,
            multi_band_type=multi_band_type,
            kwargs_likelihood=kwargs_likelihood,
            verbose=verbose,
        )
        if kwargs_pixel_grid is not None:
            self._pixel_grid_joint = PixelGrid(**kwargs_pixel_grid)
        else:
            self._pixel_grid_joint = self._joint_pixel_grid(multi_band_list)

    @property
    def pixel_grid_joint(self):
        """

        :return: PixelGrid() class instance covering the entire window of the sky including all individual patches
        """
        pass

    @staticmethod
    def _joint_pixel_grid(multi_band_list):
        """Joint PixelGrid() class instance. This routine only works when the individual
        patches have the same coordinate system orientation and pixel scale.

        :param multi_band_list: list of imaging data configuration [[kwargs_data, kwargs_psf, kwargs_numerics], [...]]
        :return: PixelGrid() class instance covering the entire window of the sky including all individual patches
        """
        pass

    def image_joint(self):
        """Patch together the individual patches of data and models.

        :return: image_joint, model_joint, norm_residuals_joint
        """
        pass

    def lens_model_joint(self):
        """Patch together the individual patches of the lens model (can be discontinues)

        :return: 2d numpy arrays of kappa_joint, magnification_joint, alpha_x_joint,
            alpha_y_joint
        """
        pass

    def source(self, num_pix, delta_pix, center=None):
        """Source in the same coordinate system as the image.

        :param num_pix: number of pixels per axes
        :param delta_pix: pixel size
        :param center: list with two entries [center_x, center_y] (optional)
        :return: 2d surface brightness grid of the reconstructed source and PixelGrid()
            instance of source grid
        """
        pass


def _update_frame_size(nx, ny, x_min, y_min, nx_i, ny_i):
    """

    :param nx: x-axis frame size prior to addition of subframe
    :param ny: y-axis frame size prior to addition of subframe
    :param x_min: lower left pixel coordinate in the prior frame coordinates of the new subframe
    :param y_min: lower left pixel coordinate in the prior frame coordinates of the new subframe
    :param nx_i: x-size of new subframe
    :param ny_i: y-size of new subframe
    :return:
    """
    if x_min < 0:
        nx += int(abs(x_min))
    else:
        nx = np.maximum(nx, int(x_min) + int(nx_i))
    if y_min < 0:
        ny += int(abs(y_min))
    else:
        ny = np.maximum(ny, int(y_min) + int(ny_i))
    return nx, ny
