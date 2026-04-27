__author__ = "nataliehogg"

# man with one sampling method always knows his posterior distribution; man with two never certain.

import numpy as np


class CobayaSampler(object):
    def __init__(self, likelihood_module, mean_start, sigma_start):
        """Wrapper for pure Metropolis--Hastings MCMC sampling with Cobaya.

        If you use this sampler, you must cite the following works:

        Lewis & Bridle,
        https://arxiv.org/abs/astro-ph/0205436

        Lewis, https://arxiv.org/abs/1304.4473

        Torrado & Lewis,
        https://arxiv.org/abs/2005.05290
         and https://ascl.net/1910.019

        For more information about Cobaya, see
        https://cobaya.readthedocs.io/en/latest/index.html

        :param likelihood_module: LikelihoodModule() instance
        :param mean_start: initial point for parameters are drawn from Gaussians with
            these means
        :param sigma_start: initial point for parameters are drawn from Gaussians with
            these standard deviations
        """

        # get the logL and parameter info from LikelihoodModule
        self._check_install()
        self._likelihood_module = likelihood_module
        self._num_params, self._param_names = self._likelihood_module.param.num_param()
        (
            self._lower_limit,
            self._upper_limit,
        ) = self._likelihood_module.param.param_limits()

        self._mean_start = mean_start
        self._sigma_start = sigma_start

    def run(self, **kwargs):
        """
        :param kwargs: dictionary of keyword arguments for Cobaya. kwargs that can be passed are:
            'proposal_widths' (standard deviation of the Gaussian from which initial point is drawn, list or dict),
            'latex' (list of LaTeX lables for params),
            'path' (where products will be saved, string),
            'force_overwrite' (whether or not to overwite previous products with the same name, bool) and
            'mpi' (to run in MPI mode, bool).
            Furthermore, all the cobaya-native kwargs for the mcmc sampler listed in the docs are available:
            https://cobaya.readthedocs.io/en/latest/sampler_mcmc.html#options-and-defaults
            except 'drag' and 'blocking', since there is no obvious parameter speed hierarchy in a strong lensing likelihood.
            If none of these kwargs are passed, the default values/settings will be used.
        """
        pass

    @staticmethod
    def _check_install():
        pass
