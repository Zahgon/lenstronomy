import numpy.linalg as linalg
import numpy as np
import lenstronomy.Util.util as util

from lenstronomy.Util.package_util import exporter

export, __all__ = exporter()


@export
class Coordinates(object):
    """Class to handle linear coordinate transformations of a square pixel image."""

    def __init__(self, transform_pix2angle, ra_at_xy_0, dec_at_xy_0):
        """Initialize the coordinate-to-pixel transform and their inverse.

        :param transform_pix2angle: 2x2 matrix, mapping of pixel to coordinate
        :param ra_at_xy_0: ra coordinate at pixel (0,0)
        :param dec_at_xy_0: dec coordinate at pixel (0,0)
        """
        self._Mpix2a = transform_pix2angle
        self._Ma2pix = linalg.inv(self._Mpix2a)
        self._ra_at_xy_0 = ra_at_xy_0
        self._dec_at_xy_0 = dec_at_xy_0
        self._x_at_radec_0, self._y_at_radec_0 = util.map_coord2pix(
            -self._ra_at_xy_0, -self._dec_at_xy_0, 0, 0, self._Ma2pix
        )

    @property
    def transform_angle2pix(self):
        """

        :return: transformation matrix from angular to pixel coordinates
        """
        pass

    @property
    def transform_pix2angle(self):
        """

        :return: transformation matrix from pixel to angular coordinates
        """
        pass

    @property
    def xy_at_radec_0(self):
        """

        :return: pixel coordinate at angular (0,0) point
        """
        pass

    @property
    def radec_at_xy_0(self):
        """

        :return: RA, DEC coordinate at (0,0) pixel coordinate
        """
        pass

    def map_coord2pix(self, ra, dec):
        """Maps the (ra,dec) coordinates of the system into the pixel coordinate of the
        image.

        :param ra: relative RA coordinate as defined by the coordinate frame
        :param dec: relative DEC coordinate as defined by the coordinate frame
        :return: (x, y) pixel coordinates
        """

        return util.map_coord2pix(
            ra, dec, self._x_at_radec_0, self._y_at_radec_0, self._Ma2pix
        )

    def map_pix2coord(self, x, y):
        """Maps the (x,y) pixel coordinates of the image into the system coordinates.

        :param x: pixel coordinate (can be 1d numpy array), defined in the center of the
            pixel
        :param y: pixel coordinate (can be 1d numpy array), defined in the center of the
            pixel
        :return: relative (RA, DEC) coordinates of the system
        """
        pass

    @property
    def pixel_area(self):
        """Angular area of a pixel in the image.

        :return: area [arcsec^2]
        """
        pass

    @property
    def pixel_width(self):
        """Size of pixel.

        :return: sqrt(pixel_area)
        """
        pass

    def coordinate_grid(self, nx, ny):
        """

        :param nx: number of pixels in x-direction
        :param ny: number of pixels in y-direction
        :return: 2d arrays with coordinates in RA/DEC with ra_coord[y-axis, x-axis]
        """
        pass

    def shift_coordinate_system(self, x_shift, y_shift, pixel_unit=False):
        """Shifts the coordinate system.

        :param x_shift: shift in x (or RA)
        :param y_shift: shift in y (or DEC)
        :param pixel_unit: bool, if True, units of pixels in input, otherwise RA/DEC
        :return: updated data class with change in coordinate system
        """
        pass

    def _shift_coordinates(self, x_shift, y_shift, pixel_unit=False):
        """Shifts the coordinate system.

        :param x_shift: shift in x (or RA)
        :param y_shift: shift in y (or DEC)
        :param pixel_unit: bool, if True, units of pixels in input, otherwise RA/DEC
        :return: updated data class with change in coordinate system
        """
        pass


@export
class Coordinates1D(Coordinates):
    """Coordinate grid described in 1-d arrays."""

    def coordinate_grid(self, nx, ny):
        """

        :param nx: number of pixels in x-direction
        :param ny: number of pixels in y-direction
        :return: 2d arrays with coordinates in RA/DEC with ra_coord[y-axis, x-axis]
        """
        pass
