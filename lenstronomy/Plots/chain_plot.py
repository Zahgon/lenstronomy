import copy

import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.axes_grid1 import make_axes_locatable


from lenstronomy.Util.package_util import exporter

export, __all__ = exporter()


@export
def plot_chain_list(chain_list, index=0, num_average=100):
    """Plots the output of a chain of samples (MCMC or PSO) with the some diagnostics of
    convergence. This routine is an example and more tests might be appropriate to
    analyse a specific chain.

    :param chain_list: list of chains with arguments [type string, samples etc...]
    :param index: index of chain to be plotted
    :param num_average: in chains, number of steps to average over in plotting diagnostics
    :return: plotting instance figure, axes (potentially multiple)
    """
    pass


@export
def plot_chain(chain, param_list):
    pass


@export
def plot_mcmc_behaviour(ax, samples_mcmc, param_mcmc, dist_mcmc=None, num_average=100):
    """Plots the MCMC behaviour and looks for convergence of the chain.

    :param ax: matplotlib.axis instance
    :param samples_mcmc: parameters sampled 2d numpy array
    :param param_mcmc: list of parameters
    :param dist_mcmc: log likelihood of the chain
    :param num_average: number of samples to average (should coincide with the number of
        samples in the emcee process)
    :return:
    """
    pass


@export
def psf_iteration_compare(kwargs_psf, **kwargs):
    """

    :param kwargs_psf: keyword arguments that initiate a PSF() class
    :param kwargs: kwargs to send to matplotlib.pyplot.matshow()
    :return:
    """
    pass
