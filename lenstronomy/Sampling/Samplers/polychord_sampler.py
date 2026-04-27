__author__ = "aymgal, johannesulf"

import os
import shutil
import numpy as np
import sys
import copy

from lenstronomy.Sampling.Samplers.base_nested_sampler import NestedSampler

__all__ = ["DyPolyChordSampler"]


class DyPolyChordSampler(NestedSampler):
    """Wrapper for dynamical nested sampling algorithm DyPolyChord by E. Higson, M.
    Hobson, W. Handley, A. Lasenby.

    papers : arXiv:1704.03459, arXiv:1804.06406
    doc : https://dypolychord.readthedocs.io
    """

    def __init__(
        self,
        likelihood_module,
        prior_type="uniform",
        prior_means=None,
        prior_sigmas=None,
        width_scale=1,
        sigma_scale=1,
        output_dir=None,
        output_basename="-",
        resume_dyn_run=False,
        polychord_settings=None,
        remove_output_dir=False,
        use_mpi=False,
    ):  # , num_mpi_procs=1):
        """
        :param likelihood_module: likelihood_module like in likelihood.py (should be callable)
        :param prior_type: 'uniform' of 'gaussian', for converting the unit hypercube to param cube
        :param prior_means: if prior_type is 'gaussian', mean for each param
        :param prior_sigmas: if prior_type is 'gaussian', std dev for each param
        :param width_scale: scale the widths of the parameters space by this factor
        :param sigma_scale: if prior_type is 'gaussian', scale the gaussian sigma by this factor
        :param output_dir: name of the folder that will contain output files
        :param output_basename: prefix for output files
        :param resume_dyn_run: if True, previous resume files will not be deleted so that previous run can be resumed
        :param polychord_settings: settings dictionary to send to pypolychord. Check dypolychord documentation for details.
        :param remove_output_dir: remove the output_dir folder after completion
        :param use_mpi: Use MPI computing if `True`
        """
        self._check_install()
        super(DyPolyChordSampler, self).__init__(
            likelihood_module,
            prior_type,
            prior_means,
            prior_sigmas,
            width_scale,
            sigma_scale,
        )

        # if use_mpi:
        #     mpi_str = 'mpirun -np {}'.format(num_mpi_procs)
        # else:
        #     mpi_str = None
        if polychord_settings == None:
            polychord_settings = {}
        self._use_mpi = use_mpi

        self._output_dir = output_dir
        self._is_master = True

        if self._use_mpi:
            from mpi4py import MPI

            self._comm = MPI.COMM_WORLD

            if self._comm.Get_rank() != 0:
                self._is_master = False
        else:
            self._comm = None

        if not resume_dyn_run:
            if self._is_master:
                if os.path.exists(self._output_dir):
                    shutil.rmtree(self._output_dir, ignore_errors=True)
                os.mkdir(self._output_dir)

        self._output_basename = output_basename
        self._settings = copy.deepcopy(polychord_settings)
        self._settings["file_root"] = self._output_basename
        self._settings["base_dir"] = self._output_dir

        if self._all_installed:
            # create the dyPolyChord callable object
            self._sampler = self._RunPyPolyChord(
                self.log_likelihood, self.prior, self.n_dims
            )
        else:
            self._sampler = None

        self._rm_output = remove_output_dir
        self._has_warned = False

    def run(self, dynamic_goal, kwargs_run):
        """Run the DyPolyChord dynamical nested sampler.

        see https://dypolychord.readthedocs.io for content of kwargs_run

        :param dynamic_goal: 0 for evidence computation, 1 for posterior computation
        :param kwargs_run: kwargs directly passed to dyPolyChord.run_dypolychord
        :return: samples, means, logZ, logZ_err, logL, ns_run
        """
        pass

    def log_likelihood(self, args):
        """Compute the log-likelihood given list of parameters.

        :param args: parameter values
        :return: log-likelihood (from the likelihood module)
        """
        return super().log_likelihood(args), []

    def _get_equal_weight_samples(self):
        """Inspired by pymultinest's Analyzer, because DyPolyChord has more or less the
        same output conventions as MultiNest."""
        pass

    def _write_equal_weights(self, samples, logL):
        # write fake output file for unit tests
        pass

    def _check_install(self):
        pass
