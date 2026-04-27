from lenstronomy.Data.psf import PSF
import lenstronomy.Util.util as util
import lenstronomy.Util.image_util as image_util
import lenstronomy.Util.kernel_util as kernel_util
import lenstronomy.Util.mask_util as mask_util

import numpy as np
import copy
from scipy import ndimage
import warnings

__all__ = ["PsfFitting"]


class PsfFitting(object):
    """Class to find subsequently a better psf The method make use of a model and
    subtracts all the non-point source components of the model from the data. If the
    model is sufficient, then the data will be a (better) representation of the actual
    PSF. The method cuts out those point sources and combines them to update the
    estimate of the PSF. This is done in an iterative procedure as the model components
    of the extended features is PSF-dependent (hopefully not too much).

    Various options can be chosen. There is no guarantee that the method works for specific data and models.

    'stacking_method': 'median', 'mean'; the different estimates of the PSF are stacked and combined together.
    The choices are:

    - 'mean': mean of pixel values as the estimator (not robust to outliers)
    - 'median': median of pixel values as the estimator (outlier rejection robust but needs >2 point sources in the data

    'block_center_neighbour': angle, radius of neighbouring point sources around their centers the estimates is ignored.
        Default is zero, meaning a not optimal subtraction of the neighbouring point sources might contaminate the
        estimate.

    'keep_psf_variance_map': bool, if True, does not replace the error term associated with the PSF estimate.
        If false, re-estimates the variance between the PSF estimates.

    'psf_symmetry': number of rotational invariant symmetries in the estimated PSF.
        =1 mean no additional symmetries. =4 means 90 deg symmetry. This is enforced by a rotatioanl stack according to
        the symmetry specified. These additional imposed symmetries can help stabelize the PSF estimate when there are
        limited constraints/number of point sources in the image.

    The procedure only requires and changes the 'point_source_kernel' in the PSF() class and the 'psf_variance_map'.
    Any previously set subgrid kernels or pixel_kernels are removed and constructed from the 'point_source_kernel'.
    """

    def __init__(self, image_model_class):
        """

        :param image_model_class: ImageModel class instance
        """
        self._image_model_class = image_model_class

    @staticmethod
    def calc_cornermask(kernelsize, psf_symmetry):
        """Calculate the completeness numerically when rotational symmetry is imposed.
        This is the simplest 'mask' which throws away anywhere the rotations are not
        fully complete ->e.g. in the corners. This ONLY accounts for information loss in
        corners, not due e.g. to losses at the edges of the images.

        :param kernelsize: int, size of kernel array
        :param psf_symmetry: int, the symmetry being imposed on the data
        :return: mask showing where the psf with symmetry n is incomplete due to
            rotation.
        """
        pass

    def update_iterative(
        self,
        kwargs_psf,
        kwargs_params,
        num_iter=10,
        keep_psf_variance_map=True,
        no_break=True,
        verbose=True,
        **kwargs_psf_update
    ):
        """

        :param kwargs_psf: keyword arguments to construct the PSF() class
        :param kwargs_params: keyword arguments of the parameters of the model components (e.g. 'kwargs_lens' etc)
        :param num_iter: number of iterations in the PSF fitting and image fitting process
        :param keep_psf_variance_map: boolean, if True keeps previous psf_variance_map
        :param no_break: boolean, if True, runs until the end regardless of the next step getting worse, and then
         reads out the overall best fit
        :param verbose: print statements informing about progress of iterative procedure
        :param kwargs_psf_update: keyword arguments providing the settings for a single iteration of the PSF, as being
         passed to update_psf() method
        :return: keyword argument of PSF constructor for PSF() class with updated PSF
        """
        pass

    def update_psf(
        self,
        kwargs_psf,
        kwargs_params,
        corner_mask=None,
        stacking_method="median",
        psf_symmetry=1,
        psf_iter_factor=0.2,
        block_center_neighbour=0,
        error_map_radius=None,
        block_center_neighbour_error_map=None,
        new_procedure=True,
        corner_symmetry=None,
        use_starred=False,
        kwargs_starred=None,
        mask_starred=None,
    ):
        """

        :param kwargs_psf: keyword arguments to construct the PSF() class
        :param kwargs_params: keyword arguments of the parameters of the model components (e.g. 'kwargs_lens' etc)
        :param stacking_method: 'median', 'mean'; the different estimates of the PSF are stacked and combined together.
         Not used if use_starred is True.
         The choices are:
         'mean': mean of pixel values as the estimator (not robust to outliers)
         'median': median of pixel values as the estimator (outlier rejection robust but needs >2 point sources in the
         data
        :param psf_symmetry: number of rotational invariant symmetries in the estimated PSF.
         =1 mean no additional symmetries. =4 means 90 deg symmetry. This is enforced by a rotatioanl stack according to
         the symmetry specified. These additional imposed symmetries can help stabelize the PSF estimate when there are
         limited constraints/number of point sources in the image.
        :param psf_iter_factor: factor in (0, 1] of ratio of old vs new PSF in the update in the iteration.
        :param block_center_neighbour: angle, radius of neighbouring point sources around their centers the estimates
         is ignored. Default is zero, meaning a not optimal subtraction of the neighbouring point sources might
         contaminate the estimate.
        :param block_center_neighbour_error_map: angle, radius of neighbouring point sources around their centers the
         estimates of the ERROR MAP is ignored. If None, then the value of block_center_neighbour is used (recommended)
        :param error_map_radius: float, radius (in arc seconds) of the outermost error in the PSF estimate
         (e.g. to avoid double counting of overlapping PSF errors), if None, all of the pixels are considered
         (unless blocked through other means)
        :param new_procedure: boolean, uses post lenstronomy 1.9.2 procedure which is more optimal for super-sampled
         PSF's
        :param corner_mask: a mask which tracks completeness due to non 90 degree rotation for PSF symmetry.
         computed before this function to save time.
        :param corner_symmetry: int, if the imposed symmetry is an odd number, the edges of the reconstructed PSF in its default form will be
         clipped at the corners. corner_symmetry
         1) tracks where the residuals are being clipped by the imposed symmetry and then
         2) creates a psf with no symmetry
         3) adds the corner_symmetry psf (which has information at the corners) to the odd symmetry PSF, in the regions
         where the odd-symmetry PSF does not have information
        :param use_starred: boolean, if True, uses the STARRED method to estimate the PSF (https://ui.adsabs.harvard.edu/abs/2023JOSS....8.5340M/abstract)
        :param kwargs_starred: dictionary, keyword arguments for the starred.procedures.psf_routines.update_PSF() method.
         Example: kwargs_starred = {'lambda_scales':2., 'lambda_hf':2., 'lambda_positivity':0.}
        :param mask_starred: array-like of shape (N, size, size), optional.
         Mask array used in the STARRED PSF iteration. Here, N corresponds to the number of PSF kernels
         (i.e., the number of point sources), and size is the pixel size of the input initial PSF.
         For supersampled PSFs, the original (pre-supersampling) size should be used.
         Each mask is applied to exclude contamination from other point sources when estimating the PSF,
         ensuring that each PSF kernel is reconstructed using only its corresponding source, respectively.

        :return: kwargs_psf_new, logL_after, error_map
        """
        pass

    def image_single_point_source(self, image_model_class, kwargs_params):
        """Return model without including the point source contributions as a list (for
        each point source individually)

        :param image_model_class: ImageModel class instance
        :param kwargs_params: keyword arguments of model component keyword argument
            lists
        :return: list of images with point source isolated
        """
        pass

    @staticmethod
    def _point_sources_list(image_model_class, kwargs_ps, kwargs_lens, k=None):
        """

        :param kwargs_ps:
        :return: list of images containing only single point sources
        """
        pass

    def cutout_psf(
        self,
        ra_image,
        dec_image,
        x,
        y,
        image_list,
        kernel_size,
        kernel_init,
        block_center_neighbour=0,
    ):
        """

        :param ra_image: coordinate array of images in angles
        :param dec_image: coordinate array of images in angles
        :param x: image position array in x-pixel
        :param y: image position array in y-pixel
        :param image_list: list of images (i.e. data - all models subtracted, except a single point source)
        :param kernel_size: width in pixel of the kernel
        :param kernel_init: initial guess of kernel (pixels that are masked are replaced by those values)
        :param block_center_neighbour: angle, radius of neighbouring point sources around their centers the estimates
         is ignored. Default is zero, meaning a not optimal subtraction of the neighbouring point sources might
         contaminate the estimate.
        :return: list of de-shifted kernel estimates
        """
        pass

    def psf_estimate_individual(
        self,
        ra_image,
        dec_image,
        point_amp,
        residuals,
        cutout_size,
        kernel_guess,
        supersampling_factor,
        block_center_neighbour,
    ):
        """

        :param ra_image: list; position in angular units of the image
        :param dec_image: list; position in angular units of the image
        :param point_amp: list of model amplitudes of point sources
        :param residuals: data - model
        :param cutout_size: pixel size of cutout around single star/quasar to be considered for the psf reconstruction
        :param kernel_guess: initial guess of super-sampled PSF
        :param supersampling_factor: int, super-sampling factor
        :param block_center_neighbour:
        :return: list of best-guess PSF's for each star based on the residual patterns
        """
        pass

    @staticmethod
    def point_like_source_cutouts(x_pos, y_pos, image_list, cutout_size):
        """Cutouts of point-like objects.

        :param x_pos: list of image positions in pixel units
        :param y_pos: list of image position in pixel units
        :param image_list: list of 2d numpy arrays with cleaned images, with all
            contaminating sources removed except the point-like object to be cut out.
        :param cutout_size: odd integer, size of cutout.
        :return: list of cutouts
        """
        pass

    @staticmethod
    def cutout_psf_single(x, y, image, mask, kernel_size, kernel_init):
        """

        :param x: x-coordinate of point source
        :param y: y-coordinate of point source
        :param image: image (i.e. data - all models subtracted, except a single point source)
        :param mask: mask of pixels in the image not to be considered in the PSF estimate (being replaced by kernel_init)
        :param kernel_size: width in pixel of the kernel
        :param kernel_init: initial guess of kernel (pixels that are masked are replaced by those values)
        :return: estimate of the PSF based on the image and position of the point source
        """
        pass

    @staticmethod
    ####Correct this based on Maverick Oh's note about lack of flux conservation.
    def combine_psf(
        kernel_list_new,
        kernel_old,
        factor=1.0,
        stacking_option="median",
        symmetry=1,
        corner_symmetry=None,
        corner_mask=None,
    ):
        ## TODO: Account for image edges/masked pixels.
        """Updates psf estimate based on old kernel and several new estimates.

        :param kernel_list_new: list of new PSF kernels estimated from the point sources
            in the image (un-normalized)
        :param kernel_old: old PSF kernel
        :param factor: weight of updated estimate based on new and old estimate,
            factor=1 means new estimate, factor=0 means old estimate
        :param stacking_option: option of stacking, mean or median
        :param symmetry: imposed symmetry of PSF estimate
        :param corner_symmetry: int, if the imposed symmetry is an odd number, the edges
            of the reconstructed PSF in its default form will be clipped at the corners.
            corner_symmetry 1) tracks where the residuals are being clipped by the
            imposed symmetry and then 2) creates a psf with symmetry=corner symmetry
            which is either 1 or 360/symm = n*90. (e.g for a symmetry 6 psf you could
            use symmetry 2 in the corners). 3) adds the corner_symmetry psf (which has
            information at the corners) to the odd symmetry PSF, in the regions where
            the odd-symmetry PSF does not have complete information.
        :return: updated PSF estimate
        """
        pass

    def error_map_estimate_new(
        self,
        psf_kernel,
        psf_kernel_list,
        ra_image,
        dec_image,
        point_amp,
        supersampling_factor,
        error_map_radius=None,
    ):
        """Relative uncertainty in the psf model (in quadrature) per pixel based on
        residuals achieved in the image.

        :param psf_kernel: PSF kernel (super-sampled)
        :param psf_kernel_list: list of individual best PSF kernel estimates (super-
            sampled)
        :param ra_image: image positions in angles
        :param dec_image: image positions in angles
        :param point_amp: image amplitude
        :param supersampling_factor: super-sampling factor
        :param error_map_radius: radius (in angle) to cut the error map
        :return: psf error map such that square of the uncertainty gets boosted by
            error_map * (psf * amp)**2
        """
        pass

    def error_map_estimate(
        self,
        kernel,
        star_cutout_list,
        amp,
        x_pos,
        y_pos,
        error_map_radius=None,
        block_center_neighbour=0,
    ):
        """Provides a psf_variance_map based on the goodness of fit of the given PSF
        kernel on the point source cutouts, their estimated amplitudes and positions.

        :param kernel: PSF kernel
        :param star_cutout_list: list of 2d arrays of cutouts of the point sources with
            all other model components subtracted
        :param amp: list of amplitudes of the estimated PSF kernel
        :param x_pos: pixel position (in original data unit, not in cutout) of the point
            sources (same order as amp and star cutouts)
        :param y_pos: pixel position (in original data unit, not in cutout) of the point
            sources (same order as amp and star cutouts)
        :param error_map_radius: float, radius (in arc seconds) of the outermost error
            in the PSF estimate (e.g. to avoid double counting of overlapping PSF erros)
        :param block_center_neighbour: angle, radius of neighbouring point sources
            around their centers the estimates is ignored. Default is zero, meaning a
            not optimal subtraction of the neighbouring point sources might contaminate
            the estimate.
        :return: relative uncertainty in the psf model (in quadrature) per pixel based
            on residuals achieved in the image
        """
        pass

    @staticmethod
    def mask_point_source(x_pos, y_pos, x_grid, y_grid, radius, i=0):
        """

        :param x_pos: x-position of list of point sources
        :param y_pos: y-position of list of point sources
        :param x_grid: x-coordinates of grid
        :param y_grid: y-coordinates of grid
        :param i: index of point source not to mask out
        :param radius: radius to mask out other point sources
        :return: a mask of the size of the image with cutouts around the position
        """
        pass
