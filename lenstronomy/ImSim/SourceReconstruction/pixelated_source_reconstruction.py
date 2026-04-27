import numpy as np
from tqdm import tqdm

import lenstronomy.Util.util as util

__all__ = ["PixelatedSourceReconstruction"]


class PixelatedSourceReconstruction(object):
    """This class defines useful functions for pixelated source plane reconstruction in
    gravitational lensing. It handles initialization of data, lens model, and PSF
    kernel, and provides methods for generating the M and b matrices (definition see
    'placeholder for Nan Zhang's paper) for source reconstruction based on different
    likelihood methods.

    All sparse matrices (sp) in this class are represented as a list of lists:
    [[y_coord, x_coord, pixel_value], ...], where [y_coord, x_coord] are
    the pixel coordinates and pixel_value is the corresponding pixel's value.
    """

    def __init__(
        self, data_class, psf_class, lens_model_class, source_pixel_grid_class
    ):
        """Initializes the PixelatedSourceReconstruction class. This sets up the
        necessary data, PSF, lens model, and source grid for subsequent source
        reconstruction matrix generation.

        :param data_class: ImageData() class instance (for the observed image data)
        :param psf_class: PSF() class instance (for the observed image data)
        :param lens_model_class: LensModel class instance
        :param source_pixel_grid_class: PixelGrid() class instance (defining the source plane grid)
        :raises ValueError:
            - If the source pixel grid has rotational components or non-uniform pixel widths.
            - If the PSF kernel size is improperly sized for interferometric likelihood methods.
        """

        self._numPix = data_class.num_pixel_axes[0]
        self._image_data = data_class.data
        self._noise_rms = data_class.background_rms
        self._C_D = data_class.C_D
        self._primary_beam = data_class.primary_beam
        self._logL_method = data_class.likelihood_method()

        # prepare for the rayshooting
        self._x_grid_data, self._y_grid_data = data_class.pixel_coordinates
        self._lens_model_class = lens_model_class

        self._source_grid_class = source_pixel_grid_class
        # Validate source grid properties: no rotation and uniform pixel width
        transform_pix2angle_source = self._source_grid_class.transform_pix2angle
        if (
            transform_pix2angle_source[0, 1] != 0
            or transform_pix2angle_source[1, 0] != 0
            or transform_pix2angle_source[0, 0] != transform_pix2angle_source[1, 1]
        ):
            raise ValueError(
                "Source grid must be non-rotational and have uniform pixel width along x and y axes. "
                "Ensure off-diagonal elements of 'transform_pix2angle_source' are zero "
                "and diagonal elements are equal."
            )

        self._nx_source, self._ny_source = self._source_grid_class.num_pixel_axes
        self._num_pixel_source = self._source_grid_class.num_pixel
        self._pixel_width_source = self._source_grid_class.pixel_width
        self._source_min_x, self._source_min_y = self._source_grid_class.radec_at_xy_0
        self._ratio_data_pixel_source_pixel = (
            data_class.pixel_area / source_pixel_grid_class.pixel_area
        )

        self._kernel = psf_class.kernel_point_source
        self._shape_kernel = self._kernel.shape

        # Validate PSF kernel size specifically for interferometric likelihood
        if self._logL_method == "interferometry_natwt":
            for check_dim in range(2):
                if self._shape_kernel[check_dim] < 2 * self._numPix - 1:
                    raise ValueError(
                        "PSF kernel size must be at least (2 * numPix - 1) "
                        "in each dimension for interferometry_natwt likelihood."
                    )

    def generate_M_b(self, kwargs_lens, verbose=False, show_progress=True):
        """Generates the M matrix and the b vector for source reconstruction based on
        the selected likelihood method. Definitions of the M and b is given by
        (placeholder for Nan Zhang's paper).

        :param kwargs_lens: List of keyword arguments for the lens_model_class.
        :param verbose: If True, print progress messages during matrix generation steps.
            Defaults to False.
        :param show_progress: If True, show progress bar of generating the M matrix.
            Defaults to True.
        :returns: (M, b) tuple, where M is the matrix and b is the vector.
        """
        pass

    def generate_M_b_diagonal_likelihood(
        self, kwargs_lens, verbose=False, show_progress=True
    ):
        """Generates M and b matrices assuming spatially uncorrelated noise with uniform
        RMS across the image. This approach is typically used for CCD image data.

        This method performs lensing, convolution, and then computes M and b.

        :param kwargs_lens: List of keyword arguments for the lens_model_class.
        :param verbose: If True, print progress messages during matrix generation steps.
            Defaults to False.
        :param show_progress: If True, show progress bar of generating the M matrix.
            Defaults to True.
        :returns: (M, b) tuple, where M is the matrix and b is the vector.
        """
        pass

    def generate_M_b_interferometry_natwt_likelihood(
        self, kwargs_lens, verbose=False, show_progress=True
    ):
        """Generates the M and b matrices for interferometric data with natural
        weighting.

        This method integrates the convolution step implicitly via specialized sparse
        product functions.

        :param kwargs_lens: List of keyword arguments for the lens_model_class.
        :param verbose: If True, print progress messages during matrix generation steps.
            Defaults to False.
        :param show_progress: If True, show progress bar of generating the M matrix.
            Defaults to True.
        :returns: (M, b) tuple, where M is the matrix and b is the vector.
        """
        pass

    def lens_pixel_source_of_a_rectangular_region(self, kwargs_lens):
        """Maps image plane pixels to source plane pixels within a specified rectangular
        source grid, considering lensing deflections and applying bilinear
        interpolation.

        :param kwargs_lens: List of keyword arguments for the lens_model_class.
        :returns: A list of lists. Each element in the outer list corresponds to a single source pixel
            within the defined source grid (ordered by their linear index). Each inner list contains
            `[y_coord, x_coord, weight]` tuples, indicating that the source pixel at this index
            contributes with `weight` to the image plane pixel at `(y_coord, x_coord)` when lensed.
        :rtype: list
        """
        pass

    def lens_an_image_by_rayshooting(self, kwargs_lens, source_image):
        """Lenses a pixelated source plane image to the image plane using ray-shooting
        and bilinear interpolation. The imput image should have the same dimension and
        coordinates defined by source_pixel_grid_class.

        This method works by iterating through each pixel in the image plane, ray-shooting back to the source
        plane to find the corresponding source coordinate, and then interpolating the flux from the input
        source image at that coordinate. This provides an approximate lensed image, as flux between exact
        source pixels is derived via interpolation. Note that the primary beam will NOT be applied on the
        lensed image in this function.

        :param kwargs_lens: List of keyword arguments for the lens_model_class.
        :param image: 2D NumPy array representing the pixelated source plane image. Expected to have
                      dimensions defined by source_pixel_grid_class.
        :type image: numpy.ndarray
        :returns: 2D NumPy array representing the lensed image in the image plane.
        :rtype: numpy.ndarray
        :raises ValueError: If the input `image` dimensions do not match the dimensions of the
                            defined source pixel grid (`self._ny_source`, `self._nx_source`).
        """
        pass

    def sparse_to_array(self, sparse):
        """Converts a sparse image representation (list of `[y_coord, x_coord, value]`
        tuples) to a 2D NumPy array.

        :param sparse: A list representing non-zero elements of the sparse image.
        :returns: A 2D NumPy array representing the full image.
        :rtype: numpy.ndarray
        """
        pass

    def sum_sparse_elementwise_product(self, sparse, ordinary):
        """Computes the element-wise sum of products between a sparse matrix and a dense
        2D NumPy array image.

        :param sparse: Sparse matrix representation (list of `[y_coord, x_coord, value]`
            tuples).
        :param ordinary: A 2D NumPy array (dense matrix).
        :returns: The sum of the element-wise products.
        :rtype: float
        """
        pass

    def sparse_convolve_and_dot_product(self, sp1, sp2, kernel=None):
        """Computes the convolution product of two sparse matrices using a given kernel.
        Equivalent to `(sp1 * kernel) . (sp2)` where '*' is convolution and '.' is dot
        product.

        :param sp1: First sparse matrix representation.
        :param sp2: Second sparse matrix representation.
        :param kernel: The 2D PSF kernel (NumPy array). Assumed to be square with odd dimensions,
                       with its center at the central pixel. If None, `self._kernel` is used
        :returns: The result of the convolution product.
        :rtype: float
        """
        pass

    def sparse_convolution(self, sp, kernel=None):
        """Performs convolution of a sparse matrix with a given kernel.

        :param sp: Sparse matrix representation.
        :param kernel: The 2D PSF kernel (NumPy array). Assumed to be square with odd dimensions,
                       with its center at the central pixel. If None, `self._kernel` is used
        :returns: A 2D NumPy array representing the convolved image.
        :rtype: numpy.ndarray
        """
        pass
