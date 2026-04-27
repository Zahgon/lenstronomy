import numpy as np
import lenstronomy.Util.util as util
from lenstronomy.Util.magnification_finite_util import setup_mag_finite

__all__ = ["LensModelExtensions"]


class LensModelExtensions(object):
    """Class with extension routines not part of the LensModel core routines."""

    def __init__(self, lensModel):
        """
        :param lensModel: instance of the LensModel() class, or with same functionalities.
         In particular, the following definitions are required to execute all functionalities presented in this class:
         def ray_shooting()
         def magnification()
         def kappa()
         def alpha()
         def hessian()

        """
        self._lensModel = lensModel

    def magnification_finite_adaptive(
        self,
        x_image,
        y_image,
        kwargs_lens,
        source_model,
        kwargs_source,
        grid_resolution,
        grid_radius_arcsec,
        axis_ratio=0.5,
        tol=0.001,
        step_size=0.05,
        use_largest_eigenvalue=True,
        fixed_aperture_size=False,
    ):
        """This method computes image magnifications with a finite-size background
        source.

        This new updates allows for more flexibility in the source light model by requiring the user to specify the source light mode, grid size and grid resolution before calling the function.

        The functions auto_raytrracing_grid_size and auto_raytracing_grid_resolution give good estimates for appropriate parameter choices for grid_radius_arcsec and grid_resolution. It can be
        much faster that magnification_finite for lens models with many deflectors and a
        compact source. This is because most pixels in a rectangular window around a
        lensed image of a compact source do not map onto the source, and therefore don't
        contribute to the integrated flux in the image plane.

        Rather than ray tracing through a rectangular grid, this routine accelerates the computation of image
        magnifications with finite-size sources by ray tracing through an elliptical region oriented such that
        tracks the surface brightness of the lensed image. The aperture size is initially quite small,
        and increases in size until the flux inside of it (and hence the magnification) converges. The orientation of
        the elliptical aperture is computed from the magnification tensor evaluated at the image coordinate.

        If for whatever reason you prefer a circular aperture to the elliptical approximation using the hessian
        eigenvectors, you can just set axis_ratio = 1.

        To use the eigenvalues of the hessian matrix to estimate the optimum axis ratio, set axis_ratio = 0.

        The default settings for the grid resolution and ray tracing window size work well for sources with fwhm between
        0.5 - 100 pc.

        :param x_image: a list or array of x coordinates [units arcsec]
        :param y_image: a list or array of y coordinates [units arcsec]
        :param kwargs_lens: keyword arguments for the lens model
        :param source_model: instance of LightModel for the source
        :kwargs_source: keyword arguments for the light profile of the source (list of dictionary)
        :param grid_resolution: the grid resolution in units arcsec/pixel; if not specified, an appropriate value will
         be estimated from the source size
        :param grid_radius_arcsec: the size of the ray tracing region in arcsec; if not specified, an appropriate value
         will be estimated from the source size
        :param axis_ratio: the axis ratio of the ellipse used for ray tracing; if axis_ratio = 0, then the eigenvalues
         the hessian matrix will be used to estimate an appropriate axis ratio. Be warned: if the image is highly
         magnified it will tend to curve out of the resulting ellipse
        :param tol: tolerance for convergence in the magnification
        :param step_size: sets the increment for the successively larger ray tracing windows
        :param use_largest_eigenvalue: bool; if True, then the major axis of the ray tracing ellipse region
         will be aligned with the eigenvector corresponding to the largest eigenvalue of the hessian matrix
        :param fixed_aperture_size: bool, if True the flux is computed inside a fixed aperture size with radius
         grid_radius_arcsec
        :return: an array of image magnifications
        """
        pass

    @staticmethod
    def _magnification_adaptive_iteration(
        flux_array,
        x_image,
        y_image,
        grid_x,
        grid_y,
        grid_r,
        r_min,
        r_max,
        lensModel,
        kwargs_lens,
        source_model,
        kwargs_source,
    ):
        """This function computes the surface brightness of coordinates in 'flux_array'
        that satisfy r_min < grid_r < r_max, where each coordinate in grid_r corresponds
        to a certain entry in flux_array. Likewise, grid_x, and grid_y.

        :param flux_array: an array that contains the flux in each pixel
        :param x_image: image x coordinate
        :param y_image: image y coordinate
        :param grid_x: an array of x coordinates
        :param grid_y: an array of y coordinates
        :param grid_r: an array of projected distances from the origin
        :param r_min: sets the inner radius of the annulus where ray tracing happens
        :param r_max: sets the outer radius of the annulus where ray tracing happens
        :param lensModel: an instance of LensModel
        :param kwargs_lens: keywords for the lens model
        :param source_model: an instance of LightModel
        :param kwargs_source: keywords for the light model
        :return: the flux array where the surface brightness has been computed for all
            pixels with r_min < grid_r < r_max.
        """

        condition1 = grid_r >= r_min
        condition2 = grid_r < r_max
        condition = np.logical_and(condition1, condition2)

        inds = np.where(condition)[0]

        xcoords = grid_x[inds] + x_image
        ycoords = grid_y[inds] + y_image
        beta_x, beta_y = lensModel.ray_shooting(xcoords, ycoords, kwargs_lens)
        flux_in_pixels = source_model.surface_brightness(beta_x, beta_y, kwargs_source)
        flux_array[inds] = flux_in_pixels

        return flux_array

    def magnification_finite(
        self,
        x_pos,
        y_pos,
        kwargs_lens,
        source_sigma=0.003,
        window_size=0.1,
        grid_number=100,
        polar_grid=False,
        aspect_ratio=0.5,
    ):
        """Returns the magnification of an extended source with Gaussian light profile.

        :param x_pos: x-axis positons of point sources
        :param y_pos: y-axis position of point sources
        :param kwargs_lens: lens model kwargs
        :param source_sigma: Gaussian sigma in arc sec in source
        :param window_size: size of window to compute the finite flux
        :param grid_number: number of grid cells per axis in the window to numerically
            compute the flux
        :return: numerically computed brightness of the sources
        """

        mag_finite = np.zeros_like(x_pos)
        deltaPix = float(window_size) / grid_number
        from lenstronomy.LightModel.Profiles.gaussian import Gaussian

        quasar = Gaussian()
        x_grid, y_grid = util.make_grid(
            numPix=grid_number, deltapix=deltaPix, subgrid_res=1
        )

        if polar_grid is True:
            a = window_size * 0.5
            b = window_size * 0.5 * aspect_ratio
            ellipse_inds = (x_grid * a**-1) ** 2 + (y_grid * b**-1) ** 2 <= 1
            x_grid, y_grid = x_grid[ellipse_inds], y_grid[ellipse_inds]

        for i in range(len(x_pos)):
            ra, dec = x_pos[i], y_pos[i]

            center_x, center_y = self._lensModel.ray_shooting(ra, dec, kwargs_lens)

            if polar_grid is True:
                theta = np.arctan2(dec, ra)
                xcoord, ycoord = util.rotate(x_grid, y_grid, theta)
            else:
                xcoord, ycoord = x_grid, y_grid

            betax, betay = self._lensModel.ray_shooting(
                xcoord + ra, ycoord + dec, kwargs_lens
            )

            I_image = quasar.function(
                betax, betay, 1.0, source_sigma, center_x, center_y
            )
            mag_finite[i] = np.sum(I_image) * deltaPix**2
        return mag_finite

    def zoom_source(
        self,
        x_pos,
        y_pos,
        kwargs_lens,
        source_sigma=0.003,
        window_size=0.1,
        grid_number=100,
        shape="GAUSSIAN",
    ):
        """Computes the surface brightness on an image with a zoomed window.

        :param x_pos: angular coordinate of center of image
        :param y_pos: angular coordinate of center of image
        :param kwargs_lens: lens model parameter list
        :param source_sigma: source size (in angular units)
        :param window_size: window size in angular units
        :param grid_number: number of grid points per axis
        :param shape: string, shape of source, supports 'GAUSSIAN' and 'TORUS
        :return: 2d numpy array
        """
        pass

    def critical_curve_tiling(
        self,
        kwargs_lens,
        compute_window=5,
        start_scale=0.5,
        max_order=10,
        center_x=0,
        center_y=0,
    ):
        """

        :param kwargs_lens: lens model keyword argument list
        :param compute_window: total window in the image plane where to search for critical curves
        :param start_scale: float, angular scale on which to start the tiling from (if there are two distinct curves in
         a region, it might only find one.
        :param max_order: int, maximum order in the tiling to compute critical curve triangles
        :param center_x: float, center of the window to compute critical curves and caustics
        :param center_y: float, center of the window to compute critical curves and caustics
        :return: list of positions representing coordinates of the critical curve (in RA and DEC)
        """
        pass

    def caustic_area(self, kwargs_lens, kwargs_caustic_num, index_vertices=0):
        """Computes the area inside a connected caustic curve.

        :param kwargs_lens: lens model keyword argument list
        :param kwargs_caustic_num: keyword arguments for the numerical calculation of
            the caustics, as input of self.critical_curve_caustics()
        :param index_vertices: integer, index of connected vortex from the output of
            self.critical_curve_caustics() of disconnected curves.
        :return: area within the caustic curve selected
        """
        pass

    def _tiling_crit(self, edge1, edge2, edge_90, max_order, kwargs_lens):
        """Tiles a rectangular triangle and compares the signs of the magnification.

        :param edge1: [ra_coord, dec_coord, magnification]
        :param edge2: [ra_coord, dec_coord, magnification]
        :param edge_90: [ra_coord, dec_coord, magnification]
        :param max_order: maximal order to fold triangle
        :param kwargs_lens: lens model keyword argument list
        :return:
        """
        pass

    def critical_curve_caustics(
        self, kwargs_lens, compute_window=5, grid_scale=0.01, center_x=0, center_y=0
    ):
        """

        :param kwargs_lens: lens model kwargs
        :param compute_window: window size in arcsec where the critical curve is computed
        :param grid_scale: numerical grid spacing of the computation of the critical curves
        :param center_x: float, center of the window to compute critical curves and caustics
        :param center_y: float, center of the window to compute critical curves and caustics
        :return: lists of ra and dec arrays corresponding to different disconnected critical curves and their caustic counterparts

        """
        pass

    def hessian_eigenvectors(self, x, y, kwargs_lens, diff=None):
        """Computes magnification eigenvectors at position (x, y)

        :param x: x-position
        :param y: y-position
        :param kwargs_lens: lens model keyword arguments
        :return: radial stretch, tangential stretch
        """
        pass

    def radial_tangential_stretch(
        self,
        x,
        y,
        kwargs_lens,
        diff=None,
        ra_0=0,
        dec_0=0,
        coordinate_frame_definitions=False,
    ):
        """Computes the radial and tangential stretches at a given position.

        :param x: x-position
        :param y: y-position
        :param kwargs_lens: lens model keyword arguments
        :param diff: float or None, finite average differential scale
        :return: radial stretch, tangential stretch
        """
        pass

    def radial_tangential_differentials(
        self,
        x,
        y,
        kwargs_lens,
        center_x=0,
        center_y=0,
        smoothing_3rd=0.001,
        smoothing_2nd=None,
    ):
        """Computes the differentials in stretches and directions.

        :param x: x-position
        :param y: y-position
        :param kwargs_lens: lens model keyword arguments
        :param center_x: x-coord of center towards which the rotation direction is
            defined
        :param center_y: x-coord of center towards which the rotation direction is
            defined
        :param smoothing_3rd: finite differential length of third order in units of
            angle
        :param smoothing_2nd: float or None, finite average differential scale of
            Hessian
        :return:
        """
        pass

    def curved_arc_estimate(
        self, x, y, kwargs_lens, smoothing=None, smoothing_3rd=0.001, tan_diff=False
    ):
        """Performs the estimation of the curved arc description at a particular
        position of an arbitrary lens profile.

        :param x: float, x-position where the estimate is provided
        :param y: float, y-position where the estimate is provided
        :param kwargs_lens: lens model keyword arguments
        :param smoothing: (optional) finite differential of second derivative (radial
            and tangential stretches)
        :param smoothing_3rd: differential scale for third derivative to estimate the
            tangential curvature
        :param tan_diff: boolean, if True, also returns the relative tangential stretch
            differential in tangential direction
        :return: keyword argument list corresponding to a CURVED_ARC profile at (x, y)
            given the initial lens model
        """
        pass

    def tangential_average(self, x, y, kwargs_lens, dr, smoothing=None, num_average=9):
        """Computes average tangential stretch around position (x, y) within dr in
        radial direction.

        :param x: x-position (float)
        :param y: y-position (float)
        :param kwargs_lens: lens model keyword argument list
        :param dr: averaging scale in radial direction
        :param smoothing: smoothing scale of derivative
        :param num_average: integer, number of points averaged over within dr in the
            radial direction
        :return:
        """
        pass

    def curved_arc_finite_area(self, x, y, kwargs_lens, dr):
        """Computes an estimated curved arc over a finite extent mimicking the
        appearance of a finite source with radius dr.

        :param x: x-position (float)
        :param y: y-position (float)
        :param kwargs_lens: lens model keyword argument list
        :param dr: radius of finite source
        :return: keyword arguments of curved arc
        """
        pass
