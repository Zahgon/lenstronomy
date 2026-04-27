"""Routines that manipulate convolution kernels."""

import numpy as np
import copy
from scipy import ndimage
import lenstronomy.Util.util as util
import lenstronomy.Util.image_util as image_util
from lenstronomy.LightModel.Profiles.gaussian import Gaussian
from lenstronomy.LightModel.Profiles.moffat import Moffat
import lenstronomy.Util.multi_gauss_expansion as mge
from lenstronomy.GalKin import velocity_util

from lenstronomy.Util.package_util import exporter

export, __all__ = exporter()


@export
def de_shift_kernel(kernel, shift_x, shift_y, iterations=20, fractional_step_size=1):
    """De-shifts a shifted kernel to the center of a pixel. This is performed
    iteratively.

    The input kernel is the solution of a linear interpolated shift of a sharper kernel
    centered in the middle of the pixel. To find the de-shifted kernel, we perform an
    iterative correction of proposed de-shifted kernels and compare its shifted version
    with the input kernel.

    :param kernel: (shifted) kernel, e.g. a star in an image that is not centered in the
        pixel grid
    :param shift_x: x-offset relative to the center of the pixel (sub-pixel shift)
    :param shift_y: y-offset relative to the center of the pixel (sub-pixel shift)
    :param iterations: number of repeated iterations of shifting a new de-shifted kernel
        and apply corrections
    :param fractional_step_size: correction factor relative to previous proposal (can be
        used for stability
    :type fractional_step_size: float (0, 1]
    :return: de-shifted kernel such that the interpolated shift boy (shift_x, shift_y)
        results in the input kernel
    """
    pass


@export
def center_kernel(kernel, iterations=20):
    """Given a kernel that might not be perfectly centered, this routine computes its
    light weighted center and then moves the center in an iterative process such that it
    is centered.

    :param kernel: 2d array (odd numbers)
    :param iterations: int, number of iterations
    :return: centered kernel
    """
    pass


@export
def kernel_make_odd(kernel_even):
    """Converts an even-sized kernel into an odd-sized kernel using quadratic
    interpolation.

    :param kernel_even: n x n kernel with n even, centered
    :return: even kernel with n+1 x n+1 centered
    """
    pass


@export
def kernel_norm(kernel):
    """

    :param kernel:
    :return: normalisation of the psf kernel
    """
    pass


@export
def subgrid_kernel(kernel, subgrid_res, odd=False, num_iter=100):
    """Creates a higher resolution kernel with subgrid resolution as an interpolation of
    the original kernel in an iterative approach.

    :param kernel: initial kernel
    :type kernel: 2d numpy array with square odd size
    :param subgrid_res: subgrid resolution required
    :type subgrid_res: integer
    :param odd: forces odd axis size return (-1 in size if even)
    :type odd: boolean
    :param num_iter: number of iterations in the de-shifting and enhancement
    :type num_iter: integer
    :return: kernel with higher resolution (larger)
    :rtype: 2d numpy array with n x subgrid size (-1 if result is even and odd=True)
    """
    pass


@export
def kernel_pixelsize_change(kernel, deltaPix_in, deltaPix_out):
    """Change the pixel size of a given kernel.

    :param kernel:
    :param deltaPix_in:
    :param deltaPix_out:
    :return:
    """
    pass


@export
def cut_psf(psf_data, psf_size, normalisation=True):
    """Cut the psf properly.

    :param psf_data: image of PSF
    :param psf_size: size of psf
    :return: re-sized and re-normalized PSF
    """
    pass


@export
def pixel_kernel(point_source_kernel, subgrid_res=7):
    """Converts a pixelised kernel of a point source to a kernel representing a uniform
    extended pixel.

    :param point_source_kernel:
    :param subgrid_res:
    :return: convolution kernel for an extended pixel
    """
    pass


@export
def kernel_average_pixel(kernel_super, supersampling_factor):
    """Computes the effective convolution kernel assuming a uniform surface brightness
    on the scale of a pixel.

    :param kernel_super: supersampled PSF of a point source (odd number per axis
    :param supersampling_factor: supersampling factor (int)
    :return:
    """
    pass


@export
def kernel_gaussian_grid(x_grid, y_grid, sigma):
    """Gaussian kernel.

    :param x: x-coordinate grid
    :param y: y-coordinate grid
    :param sigma: standard deviation of Gaussian
    :return: 2d kernel
    """
    gaussian = Gaussian()
    kernel = gaussian.function(
        x_grid, y_grid, amp=1.0, sigma=sigma, center_x=0, center_y=0
    )
    kernel /= np.sum(kernel)
    return kernel


@export
def kernel_gaussian(num_pix, delta_pix, fwhm):
    """Gaussian kernel.

    :param num_pix: number of pixels
    :param delta_pix: pixel scale
    :param fwhm: full width at half maximum
    :return: 2d kernel
    """
    sigma = util.fwhm2sigma(fwhm)
    # if kernel_numPix % 2 == 0:
    #    kernel_numPix += 1
    x_grid, y_grid = util.make_grid(num_pix, delta_pix)
    kernel = kernel_gaussian_grid(x_grid, y_grid, sigma)
    kernel = util.array2image(kernel)
    return kernel


@export
def kernel_moffat_grid(x, y, fwhm, moffat_beta):
    """Moffat kernel.

    :param x: x-coordinate grid
    :param y: y-coordinate grid
    :param fwhm: full width at half maximum
    :param moffat_beta: beta of Moffat profile
    :return: 2d kernel
    """
    pass


@export
def kernel_moffat(num_pix, delta_pix, fwhm, moffat_beta):
    """Moffat kernel.

    :param delta_pix: pixel scale of kernel
    :param num_pix: number of pixels per axis of the kernel
    :param fwhm: full width at half maximum
    :param moffat_beta: beta of Moffat profile
    :return: 2d kernel
    """
    pass


@export
def split_kernel(
    kernel_super, supersampling_kernel_size, supersampling_factor, normalized=True
):
    """Pixel kernel and subsampling kernel such that the convolution of both applied on
    an image can be performed, i.e. smaller subsampling PSF and hole in larger PSF.

    :param kernel_super: super-sampled kernel
    :param supersampling_kernel_size: size of super-sampled PSF in units of degraded
        pixels
    :param normalized: if True, preserves the sum of low and high-res kernels to be the
        sum of the original kernel, else, conserves local density
    :return: degraded kernel with hole and super-sampled kernel
    """
    pass


@export
def degrade_kernel(kernel_super, degrading_factor):
    """

    :param kernel_super: higher resolution kernel (odd number per axis)
    :param degrading_factor: degrading factor (effectively the super-sampling resolution of the kernel given
    :return: degraded kernel with odd axis number with the sum of the flux/values in the kernel being preserved
    """
    pass


def averaging_odd_kernel(kernel_super, degrading_factor):
    """"""
    pass


@export
def averaging_even_kernel(kernel_high_res, subgrid_res):
    """Makes a lower resolution kernel based on the kernel_high_res (odd numbers) and
    the subgrid_res (even number), both meant to be centered.

    :param kernel_high_res: high resolution kernel with even subsampling resolution,
        centered
    :param subgrid_res: subsampling resolution (even number)
    :return: averaged undersampling kernel
    """
    pass


@export
def cutout_source(x_pos, y_pos, image, kernelsize, shift=True):
    """Cuts out point source (e.g. PSF estimate) out of image and shift it to the center
    of a pixel.

    :param x_pos:
    :param y_pos:
    :param image:
    :param kernelsize:
    :return:
    """
    pass


@export
def fwhm_kernel(kernel):
    """

    :param kernel:
    :return:
    """
    pass


@export
def estimate_amp(data, x_pos, y_pos, psf_kernel):
    """Estimates the amplitude of a point source located at x_pos, y_pos.

    :param data:
    :param x_pos:
    :param y_pos:
    :param psf_kernel:
    :return:
    """
    numPix_x, numPix_y = np.shape(data)
    x_int = int(round(x_pos - 0.49999))
    y_int = int(round(y_pos - 0.49999))
    # TODO: make amplitude estimate not susceptible to rounding effects on which pixels to chose to estimate the amplitude
    if x_int > 2 and x_int < numPix_x - 2 and y_int > 2 and y_int < numPix_y - 2:
        mean_image = max(np.sum(data[y_int - 2 : y_int + 3, x_int - 2 : x_int + 3]), 0)
        num = len(psf_kernel)
        center = int((num - 0.5) / 2)
        mean_kernel = np.sum(
            psf_kernel[center - 2 : center + 3, center - 2 : center + 3]
        )
        amp_estimated = mean_image / mean_kernel
    else:
        amp_estimated = 0
    return amp_estimated


@export
def mge_kernel(kernel, order=5):
    """Azimutal Multi-Gaussian expansion of a pixelized kernel.

    :param kernel: 2d numpy array
    :return:
    """
    pass


@export
def match_kernel_size(image, size):
    """Matching kernel/image to a dedicated size by either expanding the image with
    zeros at the edges or chopping of the edges.

    :param image: 2d array (square with odd number of pixels)
    :param size: integer (odd number)
    :return: image with matched size, either by cutting or by adding zeros in the
        outskirts
    """
    pass
