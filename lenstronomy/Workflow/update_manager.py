import copy
import numpy as np
from lenstronomy.Sampling.parameters import Param

__all__ = ["UpdateManager"]


class UpdateManager(object):
    """This class manages the parameter constraints as they may evolve through the steps
    of the modeling.

    This includes: keeping certain parameters fixed during one modelling step
    """

    def __init__(
        self, kwargs_model, kwargs_constraints, kwargs_likelihood, kwargs_params
    ):
        """

        :param kwargs_model: keyword arguments to describe all model components used in
         class_creator.create_class_instances()
        :param kwargs_constraints: keyword arguments of the Param() class to handle parameter constraints during the
         sampling (except upper and lower limits and sampling input mean and width)
        :param kwargs_likelihood: keyword arguments of the Likelihood() class to handle parameters and settings of the
         likelihood
        :param kwargs_params: setting of the sampling bounds and initial guess mean and spread.
         The argument is organized as:
         'lens_model': [kwargs_init, kwargs_sigma, kwargs_fixed, kwargs_lower, kwargs_upper]
         'source_model': [kwargs_init, kwargs_sigma, kwargs_fixed, kwargs_lower, kwargs_upper]
         'lens_light_model': [kwargs_init, kwargs_sigma, kwargs_fixed, kwargs_lower, kwargs_upper]
         'point_source_model': [kwargs_init, kwargs_sigma, kwargs_fixed, kwargs_lower, kwargs_upper]
         'extinction_model': [kwargs_init, kwargs_sigma, kwargs_fixed, kwargs_lower, kwargs_upper]
         'special': [kwargs_init, kwargs_sigma, kwargs_fixed, kwargs_lower, kwargs_upper]

        """
        self.kwargs_model = kwargs_model
        self.kwargs_constraints = kwargs_constraints
        self.kwargs_likelihood = kwargs_likelihood

        if kwargs_model.get("lens_model_list", None) is not None:
            (
                self._lens_init,
                self._lens_sigma,
                self._lens_fixed,
                self._lens_lower,
                self._lens_upper,
            ) = kwargs_params["lens_model"]
        else:
            (
                self._lens_init,
                self._lens_sigma,
                self._lens_fixed,
                self._lens_lower,
                self._lens_upper,
            ) = ([], [], [], [], [])
        if kwargs_model.get("source_light_model_list", None) is not None:
            (
                self._source_init,
                self._source_sigma,
                self._source_fixed,
                self._source_lower,
                self._source_upper,
            ) = kwargs_params["source_model"]
        else:
            (
                self._source_init,
                self._source_sigma,
                self._source_fixed,
                self._source_lower,
                self._source_upper,
            ) = ([], [], [], [], [])
        if kwargs_model.get("lens_light_model_list", None) is not None:
            (
                self._lens_light_init,
                self._lens_light_sigma,
                self._lens_light_fixed,
                self._lens_light_lower,
                self._lens_light_upper,
            ) = kwargs_params["lens_light_model"]
        else:
            (
                self._lens_light_init,
                self._lens_light_sigma,
                self._lens_light_fixed,
                self._lens_light_lower,
                self._lens_light_upper,
            ) = ([], [], [], [], [])
        if kwargs_model.get("point_source_model_list", None) is not None:
            (
                self._ps_init,
                self._ps_sigma,
                self._ps_fixed,
                self._ps_lower,
                self._ps_upper,
            ) = kwargs_params["point_source_model"]
        else:
            (
                self._ps_init,
                self._ps_sigma,
                self._ps_fixed,
                self._ps_lower,
                self._ps_upper,
            ) = ([], [], [], [], [])
        if kwargs_model.get("optical_depth_model_list", None) is not None:
            (
                self._extinction_init,
                self._extinction_sigma,
                self._extinction_fixed,
                self._extinction_lower,
                self._extinction_upper,
            ) = kwargs_params["extinction_model"]
        else:
            (
                self._extinction_init,
                self._extinction_sigma,
                self._extinction_fixed,
                self._extinction_lower,
                self._extinction_upper,
            ) = ([], [], [], [], [])

        if kwargs_model.get("tracer_source_model_list", None) is not None:
            (
                self._tracer_source_init,
                self._tracer_source_sigma,
                self._tracer_source_fixed,
                self._tracer_source_lower,
                self._tracer_source_upper,
            ) = kwargs_params["tracer_source_model"]
        else:
            (
                self._tracer_source_init,
                self._tracer_source_sigma,
                self._tracer_source_fixed,
                self._tracer_source_lower,
                self._tracer_source_upper,
            ) = ([], [], [], [], [])

        if "special" in kwargs_params:
            (
                self._special_init,
                self._special_sigma,
                self._special_fixed,
                self._special_lower,
                self._special_upper,
            ) = kwargs_params["special"]
        else:
            (
                self._special_init,
                self._special_sigma,
                self._special_fixed,
                self._special_lower,
                self._special_upper,
            ) = ({}, {}, {}, {}, {})
        self._kwargs_temp = self.init_kwargs

    # TODO: check compatibility with number of point sources provided as well as other parameter labeling
    # TODO: give raise statement if sigma value is =0

    @property
    def init_kwargs(self):
        """Return the initial state of the parameters.

        :return: keyword arguments for all model components of the initial mean model
            proposition in the sampling
        """
        pass

    @property
    def _init_kwargs(self):
        """Keyword arguments for all model components of the initial mean model
        proposition in the sampling.

        :return: list of keyword arguments
        """
        pass

    @property
    def sigma_kwargs(self):
        """Return the sigma values of the parameters.

        :return: keyword arguments for all model components of the initial 1-sigma width
            proposition in the sampling
        """
        pass

    @property
    def _lower_kwargs(self):
        pass

    @property
    def _upper_kwargs(self):
        pass

    @property
    def lower_kwargs(self):
        """Return the lower bounds of the parameters.

        :return: keyword arguments for all model components of the lower bound
            proposition in the sampling
        """
        pass

    @property
    def upper_kwargs(self):
        """Return the upper bounds of the parameters.

        :return: keyword arguments for all model components of the upper bound
            proposition in the sampling
        """
        pass

    @property
    def fixed_kwargs(self):
        pass

    @property
    def fixed_kwargs_updated_list(self):
        """

        :return: list of fixed arguments including all settings
        """
        pass

    def check_initial_state(self):
        """Checks if initial state is within the bounds in all parameters returns a
        warning for specific arguments being out of the bounds.

        #TODO: checks whether parameters match the model definitions

        :return:
        """
        pass

    def set_init_state(self):
        """Set the current state of the parameters to the initial one.

        :return:
        """
        pass

    @property
    def parameter_state(self):
        """

        :return: parameter state saved in this class
        """
        pass

    def best_fit(self, bijective=False):
        """Best fit (max likelihood) position for all the model parameters.

        :param bijective: boolean, if True, returns the parameters in the argument of
            the sampling that might deviate from the convention of the ImSim module. For
            example, if parameterized in the image position, the parameters remain in
            the image plane rather than being mapped to the source plane.
        :return: kwargs_result with all the keyword arguments of the best fit for the
            model components
        """
        pass

    def update_param_state(
        self,
        kwargs_lens=None,
        kwargs_source=None,
        kwargs_lens_light=None,
        kwargs_ps=None,
        kwargs_special=None,
        kwargs_extinction=None,
        kwargs_tracer_source=None,
    ):
        """Updates the temporary state of the parameters being saved. ATTENTION: Any
        previous knowledge gets lost if you call this function.

        :param kwargs_lens:
        :param kwargs_source:
        :param kwargs_lens_light:
        :param kwargs_ps:
        :param kwargs_special:
        :param kwargs_extinction:
        :param kwargs_tracer_source:
        :return:
        """
        pass

    def update_param_value(self, lens=None, source=None, lens_light=None, ps=None):
        """Set a model parameter to a specific value.

        :param lens: [[i_model, ['param1', 'param2',...], [...]]
        :param source: [[i_model, ['param1', 'param2',...], [...]]
        :param lens_light: [[i_model, ['param1', 'param2',...], [...]]
        :param ps: [[i_model, ['param1', 'param2',...], [...]]
        :return: 0, the value of the param is overwritten
        """
        pass

    @property
    def param_class(self):
        """Creating instance of lenstronomy Param() class. It uses the keyword arguments
        in self.kwargs_constraints as __init__() arguments, as well as
        self.kwargs_model, and the set of kwargs_fixed___, kwargs_lower___,
        kwargs_upper___ arguments for lens, lens_light, source, point source, extinction
        and special parameters.

        :return: instance of the Param class with the recent options and bounds
        """
        pass

    def update_kwargs_model(self, kwargs_special):
        """Update the kwargs_model with the new kwargs_special."""
        kwargs_model, update_bool = self.param_class.update_kwargs_model(kwargs_special)
        if update_bool:
            self.kwargs_model = kwargs_model

        return kwargs_model

    def update_options(
        self, kwargs_model=None, kwargs_constraints=None, kwargs_likelihood=None
    ):
        """
        updates the options by overwriting the kwargs with the new ones being added/changed
        WARNING: some updates may not be valid depending on the model options. Use carefully!

        :param kwargs_model: keyword arguments to describe all model components used in
         class_creator.create_class_instances() that are updated from previous arguments
        :param kwargs_constraints:
        :param kwargs_likelihood:
        :return: kwargs_model, kwargs_constraints, kwargs_likelihood
        """
        pass

    def update_limits(
        self,
        change_source_lower_limit=None,
        change_source_upper_limit=None,
        change_lens_lower_limit=None,
        change_lens_upper_limit=None,
    ):
        """Updates the limits (lower and upper) of the update manager instance.

        :param change_source_lower_limit: [[i_model, ['param_name1', 'param_name2', ...], [value1, value2, ...]]]
        :param change_lens_lower_limit: [[i_model, ['param_name1', 'param_name2', ...], [value1, value2, ...]]]
        :param change_source_upper_limit: [[i_model, ['param_name1', 'param_name2', ...], [value1, value2, ...]]]
        :param change_lens_upper_limit: [[i_model, ['param_name1', 'param_name2', ...], [value1, value2, ...]]]
        :return: updates internal state of lower and upper limits accessible from outside
        """
        pass

    def update_sigmas(
        self,
        change_sigma_lens=None,
        change_sigma_source=None,
        change_sigma_lens_light=None,
    ):
        """Updates individual estimated uncertainty levels for the initialization of
        search and sampling algorithms.

        :param change_sigma_lens: [[i_model, ['param_name1', 'param_name2', ...], [value1, value2, ...]]]
        :param change_sigma_source: [[i_model, ['param_name1', 'param_name2', ...], [value1, value2, ...]]]
        :param change_sigma_lens_light: [[i_model, ['param_name1', 'param_name2', ...], [value1, value2, ...]]]
        :return: updated internal state of the spread to initialize samplers
        """
        pass

    @staticmethod
    def _update_kwargs_list(change_list, kwargs_list_previous):
        """

        :param change_list: input format of def update_limits [[i_model, ['param_name1', 'param_name2', ...],
         [value1, value2, ...]]]
        :param kwargs_list_previous: keyword argument list
        :return: update limits
        """
        pass

    def update_fixed(
        self,
        lens_add_fixed=None,
        source_add_fixed=None,
        lens_light_add_fixed=None,
        ps_add_fixed=None,
        special_add_fixed=None,
        tracer_source_add_fixed=None,
        lens_remove_fixed=None,
        source_remove_fixed=None,
        lens_light_remove_fixed=None,
        ps_remove_fixed=None,
        special_remove_fixed=None,
        tracer_source_remove_fixed=None,
    ):
        """Adds or removes the values of the keyword arguments that are stated in the
        _add_fixed to the existing fixed arguments. convention for input arguments are:
        [[i_model, ['param_name1', 'param_name2', ...], [value1, value2, ...
        (optional)], [], ...]

        :param lens_add_fixed: added fixed parameter in lens model
        :param source_add_fixed: added fixed parameter in source model
        :param lens_light_add_fixed: added fixed parameter in lens light model
        :param ps_add_fixed: added fixed parameter in point source model
        :param special_add_fixed: added fixed parameter in special model
        :param tracer_source_add_fixed: added fixed parameter in tracer source model
        :param lens_remove_fixed: remove fixed parameter in lens model
        :param source_remove_fixed: remove fixed parameter in source model
        :param lens_light_remove_fixed: remove fixed parameter in lens light model
        :param ps_remove_fixed: remove fixed parameter in point source model
        :param special_remove_fixed: remove fixed parameter in special model
        :param tracer_source_remove_fixed: remove fixed parameter in tracer source model
        :return: updated kwargs fixed
        """
        pass

    @staticmethod
    def _add_fixed(kwargs_model, kwargs_fixed, add_fixed):
        """

        :param kwargs_model: model parameters
        :param kwargs_fixed: parameters that are held fixed (even before)
        :param add_fixed: additional fixed parameters
         [[i_model, ['param_name1', 'param_name2', ...], [value1, value2, ... (optional)], [], ...]
        :return: updated kwargs_fixed
        """
        pass

    @staticmethod
    def _remove_fixed(kwargs_fixed, remove_fixed):
        """

        :param kwargs_fixed: fixed parameters (before)
        :param remove_fixed: list of parameters to be removed from the fixed list and initialized by the valuye of
         kwargs_model [[i_model, ['param_name1', 'param_name2', ...]], [], ...]
        :return: updated kwargs fixed parameters
        """
        pass

    def fix_image_parameters(self, image_index=0):
        """Fixes all parameters that are only assigned to a specific image. This allows
        to sample only parameters that constraint by the fitting of a sub-set of the
        images.

        :param image_index: index
        :return: None
        """
        pass


def _compare_bounds(
    init_kwargs,
    lower_kwargs,
    upper_kwargs,
    fixed_kwargs,
    model_index=None,
    model_class=None,
):
    """Raises Warnings when parameters are out of bounds.

    :param init_kwargs: dictionary of initial parameters
    :param lower_kwargs: lower bound dictionary
    :param upper_kwargs: upper bound dictionary
    :param model_index: integer of the index of the model in a certain model class
    :param model_class: string of model class
    :return: None
    """
    pass
