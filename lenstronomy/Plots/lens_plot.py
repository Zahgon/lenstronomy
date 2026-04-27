import lenstronomy.Util.util as util
from lenstronomy.Util.param_util import shear_cartesian2polar
import lenstronomy.Util.simulation_util as sim_util
import matplotlib.pyplot as plt
from matplotlib import patches
import numpy as np
from mpl_toolkits.axes_grid1 import make_axes_locatable
from lenstronomy.LensModel.lens_model_extensions import LensModelExtensions
from lenstronomy.LensModel.Profiles.curved_arc_spp import center_deflector
from lenstronomy.Data.imaging_data import ImageData
from lenstronomy.Plots import plot_util
import scipy.ndimage as ndimage
from lenstronomy.Data.pixel_grid import PixelGrid

from lenstronomy.Util.package_util import exporter

export, __all__ = exporter()


_NAME_LIST = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K"]

# TODO define coordinate grid beforehand, e.g. kwargs_data
# TODO feed in PointSource instance?


@export
def lens_model_plot(
    ax,
    lensModel,
    kwargs_lens,
    numPix=500,
    deltaPix=0.01,
    sourcePos_x=0,
    sourcePos_y=0,
    point_source=False,
    with_caustics=False,
    with_convergence=True,
    coord_center_ra=0,
    coord_center_dec=0,
    coord_inverse=False,
    fast_caustic=True,
    name_list=None,
    index=None,
    color_value="k",
    **kwargs,
):
    """Plots a lens model (convergence) and the critical curves and caustics.

    :param ax: matplotlib axis instance
    :param lensModel: LensModel() class instance
    :param kwargs_lens: lens model keyword argument list
    :param numPix: total number of pixels (for convergence map)
    :param deltaPix: width of pixel (total frame size is deltaPix x numPix)
    :param sourcePos_x: float, x-position of point source (image positions computed by
        the lens equation)
    :param sourcePos_y: float, y-position of point source (image positions computed by
        the lens equation)
    :param point_source: bool, if True, illustrates and computes the image positions of
        the point source
    :param with_caustics: bool, if True, illustrates the critical curve and caustics of
        the system
    :param with_convergence: bool, if True, illustrates the convergence map
    :param coord_center_ra: float, x-coordinate of the center of the frame
    :param coord_center_dec: float, y-coordinate of the center of the frame
    :param coord_inverse: bool, if True, inverts the x-coordinates to go from right-to-
        left (effectively the RA definition)
    :param fast_caustic: boolean, if True, uses faster but less precise caustic
        calculation (might have troubles for the outer caustic (inner critical curve)
    :param with_convergence: boolean, if True, plots the convergence of the deflector
    :param name_list: list of strings, longer or equal the number of point sources. If changing this parameter, input as name_list=[...]
    :param index: number of sources, an integer number. Default None.
    :return: matplotlib axis instance with plot
    """
    pass


def convergence_plot(
    ax,
    pixel_grid,
    lens_model,
    kwargs_lens,
    extent=None,
    vmin=-1,
    vmax=1,
    cmap="Greys",
    with_color_bar=False,
    colorbar_label=r"$\log_{10}(\kappa)$",
    font_size=20,
    **kwargs,
):
    """Plot convergence.

    :param ax: matplotlib axis instance
    :param pixel_grid: lenstronomy PixelGrid() instance (or class with inheritance of
        PixelGrid()
    :param lens_model: LensModel() class instance
    :param kwargs_lens: lens model keyword argument list
    :param extent: [[min, max] [min, max]] of frame
    :param vmin: matplotlib vmin
    :param vmax: matplotlib vmax
    :param cmap: matplotlib cmap
    :param kwargs: keyword arguments for matshow
    :param with_color_bar: bool, if True, shows color bar
    :param colorbar_label: string, label of color bar
    :param font_size: int, font size of color bar label
    :return: matplotlib axis instance with convergence plot
    """
    pass


def caustics_plot(
    ax,
    pixel_grid,
    lens_model,
    kwargs_lens,
    fast_caustic=True,
    coord_inverse=False,
    color_crit="r",
    color_caustic="g",
    *args,
    **kwargs,
):
    """

    :param ax: matplotlib axis instance
    :param pixel_grid: lenstronomy PixelGrid() instance (or class with inheritance of PixelGrid()
    :param lens_model: LensModel() class instance
    :param kwargs_lens: lens model keyword argument list
    :param fast_caustic: boolean, if True, uses faster but less precise caustic calculation
     (might have troubles for the outer caustic (inner critical curve)
    :param coord_inverse: bool, if True, inverts the x-coordinates to go from right-to-left
     (effectively the RA definition)
    :param color_crit: string, color of critical curve
    :param color_caustic: string, color of caustic curve
    :param args: argument for plotting curve
    :param kwargs: keyword arguments for plotting curves
    :return: updated matplotlib axis instance
    """
    pass


def point_source_plot(
    ax,
    pixel_grid,
    lens_model,
    kwargs_lens,
    source_x,
    source_y,
    name_list=None,
    index=None,
    solver_type="lenstronomy",
    kwargs_solver={},
    color="k",
    **kwargs,
):
    """Plots and illustrates images of a point source. The plotting routine orders the
    image labels according to the arrival time and illustrates a diamond shape of the
    size of the magnification. The coordinates are chosen in pixel coordinates.

    :param ax: matplotlib axis instance
    :param pixel_grid: lenstronomy PixelGrid() instance (or class with inheritance of
        PixelGrid()
    :param lens_model: LensModel() class instance
    :param kwargs_lens: lens model keyword argument list
    :param source_x: x-position of source
    :param source_y: y-position of source
    :param name_list: list of names of images
    :param name_list: list of strings, longer or equal the number of point sources. If changing this parameter, input as name_list=[[...], [...]]
    :param index: number of sources, an integer number. Default None.
    :param color: string representing the color for the source's images. Default "k".
    :param solver_type: string, type of solver to find the image positions ('lenstronomy', 'analytical' or 'stochastic')
    :param kwargs_solver: keyword arguments for the solver
    :param kwargs: additional plotting keyword arguments
    :return: matplotlib axis instance with figure
    """
    pass


@export
def arrival_time_surface(
    ax,
    lensModel,
    kwargs_lens,
    numPix=500,
    deltaPix=0.01,
    sourcePos_x=0,
    sourcePos_y=0,
    with_caustics=False,
    point_source=False,
    n_levels=10,
    kwargs_contours=None,
    image_color_value=None,
    letter_font_size=20,
    name_list=None,
):
    """

    :param ax: matplotlib axis instance
    :param lensModel: LensModel() class instance
    :param kwargs_lens: lens model keyword argument list
    :param numPix:
    :param deltaPix:
    :param sourcePos_x:
    :param sourcePos_y:
    :param with_caustics:
    :param point_source:
    :param name_list: list of names of images
    :type name_list: list of strings, longer or equal the number of point sources
    :return:
    """
    pass


@export
def curved_arc_illustration(
    ax, lensModel, kwargs_lens, with_centroid=True, stretch_scale=0.1, color="k"
):
    """

    :param ax: matplotlib axis instance
    :param lensModel: LensModel() instance
    :param kwargs_lens: list of lens model keyword arguments (only those of CURVED_ARC considered
    :param with_centroid: plots the center of the curvature radius
    :param stretch_scale: float, relative scale of banana to the tangential and radial stretches
     (effectively intrinsic source size)
    :param color: string, matplotlib color for plot
    :return: matplotlib axis instance
    """
    pass

    # plot coordinate frame and scale


@export
def plot_arc(
    ax,
    tangential_stretch,
    radial_stretch,
    curvature,
    direction,
    center_x,
    center_y,
    stretch_scale=0.1,
    with_centroid=True,
    linewidth=1,
    color="k",
    dtan_dtan=0,
):
    """

    :param ax: matplotlib.axes instance
    :param tangential_stretch: float, stretch of intrinsic source in tangential direction
    :param radial_stretch: float, stretch of intrinsic source in radial direction
    :param curvature: 1/curvature radius
    :param direction: float, angle in radian
    :param center_x: center of source in image plane
    :param center_y: center of source in image plane
    :param with_centroid: plots the center of the curvature radius
    :param stretch_scale: float, relative scale of banana to the tangential and radial stretches
     (effectively intrinsic source size)
    :param linewidth: linewidth
    :param color: color
    :type color: string in matplotlib color convention
    :param dtan_dtan: tangential eigenvector differential in tangential direction (not implemented yet as illustration)
    :return:
    """
    pass

    # TODO add different colors for each quarter to identify parities


@export
def distortions(
    lensModel,
    kwargs_lens,
    num_pix=100,
    delta_pix=0.05,
    center_ra=0,
    center_dec=0,
    differential_scale=0.0001,
    smoothing_scale=None,
    **kwargs,
):
    """

    :param lensModel: LensModel instance
    :param kwargs_lens: lens model keyword argument list
    :param num_pix: number of pixels per axis
    :param delta_pix: pixel scale per axis
    :param center_ra: center of the grid
    :param center_dec: center of the grid
    :param differential_scale: scale of the finite derivative length in units of angles
    :param smoothing_scale: float or None, Gaussian FWHM of a smoothing kernel applied before plotting
    :return: matplotlib instance with different panels
    """
    pass


def stretch_plot(
    ax,
    lens_model,
    kwargs_lens,
    plot_grid=None,
    scale=1,
    ellipse_color="k",
    max_stretch=np.inf,
    **patch_kwargs,
):
    """Plots ellipses at each point on a grid, scaled corresponding to the local
    Jacobian eigenvalues.

    :param ax: matplotib axis instance
    :param lens_model: LensModel instance
    :param kwargs_lens: lens model keyword argument list
    :param plot_grid: pixelgrid instance at which to draw ellipses. 'None' uses default.
    :param scale: scales sizes of drawn ellipses, bigger number=larger
    :param ellipse_color: color of ellipses, defaults to black
    :param max_stretch: optional max amount to stretch ellipses which sometimes diverge
    :param patch_kwargs: additional keyword arguments for creating ellipse patch
    :return: matplotlib axis instance with figure
    """
    pass


def shear_plot(
    ax,
    lens_model,
    kwargs_lens,
    plot_grid=None,
    scale=5,
    color="k",
    max_stretch=np.inf,
    **kwargs,
):
    """Plots combined internal+external shear at each point on a grid, represented by
    pseudovectors in the direction of local shear with length corresponding to shear
    magnitude.

    :param ax: matplotib axis instance
    :param lens_model: LensModel instance
    :param kwargs_lens: lens model keyword argument list
    :param plot_grid: pixelgrid instance at which to draw pseudovectors
    :param scale: scales sizes of drawn pseudovectors, smaller number=larger vectors
    :param color: color of pseudovectors, defaults to black
    :param max_stretch: optional max amount to stretch ellipses which sometimes diverge
    :param kwargs: additional plotting keyword arguments
    :return: matplotlib axis instance with figure
    """
    pass
