import lenstronomy.Util.util as util

instrument_name_list = ["LSST"]
observation_name_list = ["LSST_g_band", "LSST_r_band", "LSST_i_band"]

__all__ = ["observation_constructor"]


def observation_constructor(instrument_name, observation_name):
    """

    :param instrument_name: string, name of instrument referenced in this file
    :param observation_name: string, name of observation referenced in this file
    :return: instance of the SimulationAPI.data_type instance
    """
    pass


LSST_camera = {"read_noise": 10, "pixel_scale": 0.263, "ccd_gain": 4.5}

LSST_g_band_obs = {
    "exposure_time": 90.0,
    "sky_brightness": 21.7,
    "magnitude_zero_point": 30,
    "num_exposures": 10,
    "seeing": 0.9,
    "psf_type": "GAUSSIAN",
}

LSST_r_band_obs = {
    "exposure_time": 90.0,
    "sky_brightness": 20.7,
    "magnitude_zero_point": 30,
    "num_exposures": 10,
    "seeing": 0.9,
    "psf_type": "GAUSSIAN",
}

LSST_i_band_obs = {
    "exposure_time": 90.0,
    "sky_brightness": 20.1,
    "magnitude_zero_point": 30,
    "num_exposures": 10,
    "seeing": 0.9,
    "psf_type": "GAUSSIAN",
}
