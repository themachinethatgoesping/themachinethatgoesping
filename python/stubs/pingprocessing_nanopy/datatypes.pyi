"""Format-independent ping data type interfaces and calibration classes"""

from collections.abc import Sequence
import enum
from typing import Annotated, Final, overload

import numpy
from numpy.typing import NDArray

import themachinethatgoesping.algorithms_nanopy.geoprocessing.datastructures
import themachinethatgoesping.algorithms_nanopy.geoprocessing.raytracers2
import themachinethatgoesping.algorithms_nanopy.pingtools
import themachinethatgoesping.algorithms_nanopy.signalprocessing.datastructures
import themachinethatgoesping.navigation_nanopy
import themachinethatgoesping.navigation_nanopy.datastructures
import themachinethatgoesping.tools_nanopy.vectorinterpolators
import themachinethatgoesping.tools_nanopy.vectorinterpolators.bivectorinterpolators


class AmplitudeCalibration:
    @overload
    def __init__(self) -> None: ...

    @overload
    def __init__(self, system_offset: float) -> None: ...

    @overload
    def __init__(self, arg: AmplitudeCalibration, /) -> None: ...

    def get_per_beam_offsets(self, beamangles: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')]) -> Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')]: ...

    def get_per_sample_offsets(self, ranges: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')]) -> Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')]: ...

    def apply_beam_sample_correction(self, wci: Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], absorption_db_m: float | None, tvg_factor: float | None, mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')]: ...

    def apply_beam_sample_correction_per_beam(self, wci: Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], absorption_db_m_per_beam: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], tvg_factor: float | None, mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')]:
        """
        Apply beam and sample corrections with per-beam absorption
        coefficients.

        This overload supports per-beam absorption coefficients for multi-
        sector sonars (e.g., Kongsberg) where each transmit sector may have a
        different absorption value.

        Args:
            wci: The input 2D tensor (beams x samples).
            beam_angles: A 1D tensor of beam angles (size = number of beams).
            ranges: A 1D tensor of ranges in meters (size = number of
                    samples).
            absorption_db_m_per_beam: A 1D tensor of absorption coefficients
                                      in dB/m per beam.
            tvg_factor: Optional time-varying gain factor.
            mp_cores: Number of parallel cores (default = 1).

        Template Args:
            t_xtensor_2d: Type of the 2D water column image tensor.
            t_xtensor_1d: Type of the 1D tensor for beam angles, ranges, and
                          absorption.

        Returns:
            Corrected 2D tensor.
        """

    def inplace_beam_sample_correction(self, wci: Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], absorption_db_m: float | None, tvg_factor: float | None, min_beam_index: int | None = None, max_beam_index: int | None = None, mp_cores: int = 1) -> None: ...

    def inplace_beam_sample_correction_per_beam(self, wci: Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], absorption_db_m_per_beam: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], tvg_factor: float | None, min_beam_index: int | None = None, max_beam_index: int | None = None, mp_cores: int = 1) -> None:
        """
        Inplace apply beam and sample corrections with per-beam absorption
        coefficients.

        This overload supports per-beam absorption coefficients for multi-
        sector sonars (e.g., Kongsberg) where each transmit sector may have a
        different absorption value.

        Args:
            wci: The input 2D tensor to be modified in-place (beams x
                 samples).
            beam_angles: A 1D tensor of beam angles (size = number of beams).
            ranges: A 1D tensor of ranges in meters (size = number of
                    samples).
            absorption_db_m_per_beam: A 1D tensor of absorption coefficients
                                      in dB/m per beam.
            tvg_factor: Optional time-varying gain factor.
            min_beam_index: Optional minimum beam index.
            max_beam_index: Optional maximum beam index.
            mp_cores: Number of parallel cores (default = 1).

        Template Args:
            t_xtensor_2d: Type of the 2D water column image tensor.
            t_xtensor_1d: Type of the 1D tensor for beam angles, ranges, and
                          absorption.
        """

    def get_system_offset(self) -> float: ...

    def has_system_offset(self) -> bool: ...

    def set_system_offset(self, value: float) -> None: ...

    def set_offset_per_beamangle(self, beamangle: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], offset: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')]) -> None: ...

    def has_offset_per_beamangle(self) -> bool: ...

    def set_offset_per_range(self, range: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], offset: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')]) -> None: ...

    def has_offset_per_range(self) -> bool: ...

    @overload
    def set_offset_per_beamangle_and_range(self, beamangles: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], values: Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')]) -> None: ...

    @overload
    def set_offset_per_beamangle_and_range(self, offset_per_beamangle_and_range: themachinethatgoesping.tools_nanopy.vectorinterpolators.bivectorinterpolators.BiAkimaInterpolatorF) -> None: ...

    def has_offset_per_beamangle_and_range(self) -> bool: ...

    def get_interpolator_offset_per_beamangle(self) -> themachinethatgoesping.tools_nanopy.vectorinterpolators.AkimaInterpolatorF: ...

    def get_interpolator_offset_per_range(self) -> themachinethatgoesping.tools_nanopy.vectorinterpolators.AkimaInterpolatorF: ...

    def get_interpolator_offset_per_beamangle_and_range(self) -> themachinethatgoesping.tools_nanopy.vectorinterpolators.bivectorinterpolators.BiAkimaInterpolatorF: ...

    def __eq__(self, other: AmplitudeCalibration) -> bool: ...

    def copy(self) -> AmplitudeCalibration:
        """return a copy using the c++ default copy constructor"""

    def __copy__(self) -> AmplitudeCalibration: ...

    def __deepcopy__(self, arg: dict, /) -> AmplitudeCalibration: ...

    def to_binary(self, resize_buffer: bool = True) -> bytes:
        """convert object to bytearray"""

    @staticmethod
    def from_binary(buffer: bytes, check_buffer_is_read_completely: bool = True) -> AmplitudeCalibration:
        """create T_CLASS object from bytearray"""

    def __getstate__(self) -> bytes: ...

    def __setstate__(self, arg: bytes, /) -> None: ...

    def __hash__(self) -> int:
        """hash function implemented using binary_hash"""

    def hash(self) -> int:
        """hash function implemented using binary_hash"""

    def __str__(self) -> str:
        """Return object information as string"""

    def __repr__(self) -> str:
        """Return object information as string"""

    def info_string(self, float_precision: int = 3, superscript_exponents: bool = True) -> str:
        """Return object information as string"""

    def print(self, float_precision: int = 3, superscript_exponents: bool = True) -> None:
        """Print object information"""

class t_calibration_type(enum.Enum):
    """Calibration type for water column data processing"""

    power = 0
    """
    power calibration (Received amplitudes computed to power, no
    absorption, no spreading loss)
    """

    rp = 1
    """
    power derived point scattering (uncalibrated TS without parameter and
    absorption compensation)
    """

    rv = 2
    """
    power derived volume scattering (uncalibrated SV without parameter and
    absorption compensation)
    """

    pp = 3
    """
    power derived point scattering (uncalibrated TS without parameter
    compensation)
    """

    pv = 4
    """
    power derived volume scattering (uncalibrated SV without parameter
    compensation)
    """

    ap = 5
    """amplitude derived point scattering (uncalibrated TS)"""

    av = 6
    """amplitude derived volume scattering (uncalibrated SV)"""

    sp = 7
    """point scattering (uncompensated TS)"""

    sv = 8
    """volume scattering SV"""

class o_calibration_type:
    """
    Helper class to convert between strings and enum values of type 't_calibration_type'
    """

    @overload
    def __init__(self, value: t_calibration_type = t_calibration_type.power) -> None:
        """Construct from enum value"""

    @overload
    def __init__(self, value: str) -> None: ...

    @overload
    def __init__(self, value: int) -> None:
        """Construct from string"""

    @property
    def value(self) -> t_calibration_type:
        """enum value"""

    @value.setter
    def value(self, arg: t_calibration_type, /) -> None: ...

    __default_value__: Final[t_calibration_type] = ...
    """default enum value when constructing without arguments"""

    @overload
    def __eq__(self, arg: o_calibration_type, /) -> bool: ...

    @overload
    def __eq__(self, arg: t_calibration_type, /) -> bool: ...

    @overload
    def __eq__(self, arg: int, /) -> bool: ...

    @overload
    def __eq__(self, arg: str, /) -> bool: ...

    def copy(self) -> o_calibration_type:
        """return a copy using the c++ default copy constructor"""

    def __copy__(self) -> o_calibration_type: ...

    def __deepcopy__(self, arg: dict, /) -> o_calibration_type: ...

    def to_binary(self, resize_buffer: bool = True) -> bytes:
        """convert object to bytearray"""

    @staticmethod
    def from_binary(buffer: bytes, check_buffer_is_read_completely: bool = True) -> o_calibration_type:
        """create T_CLASS object from bytearray"""

    def __getstate__(self) -> bytes: ...

    def __setstate__(self, arg: bytes, /) -> None: ...

    def __hash__(self) -> int:
        """hash function implemented using binary_hash"""

    def hash(self) -> int:
        """hash function implemented using binary_hash"""

    def __str__(self) -> str:
        """Return the name of the enum value (safe for unregistered values)"""

    def __repr__(self) -> str:
        """Return object information as string"""

    def info_string(self, float_precision: int = 3, superscript_exponents: bool = True) -> str:
        """Return object information as string"""

    def print(self, float_precision: int = 3, superscript_exponents: bool = True) -> None:
        """Print object information"""

class WaterColumnCalibration:
    @overload
    def __init__(self, tvg_absorption_db_m: float = 0.0, tvg_factor: float = 0.0) -> None: ...

    @overload
    def __init__(self, power_calibration: AmplitudeCalibration = ..., ap_calibration: AmplitudeCalibration = ..., av_calibration: AmplitudeCalibration = ..., tvg_absorption_db_m: float = 0.0, tvg_factor: float = 0.0) -> None: ...

    def set_absorption_db_m(self, absorption_db_m: float | None) -> None: ...

    def get_absorption_db_m(self) -> float: ...

    def has_valid_absorption_db_m(self) -> bool: ...

    def get_tvg_absorption_db_m(self) -> float: ...

    def get_tvg_factor(self) -> float: ...

    def get_absorption_to_apply(self, absorption_db_m: float | None = None) -> float | None: ...

    def get_tvg_factor_to_apply(self, tvg_factor: float) -> float | None: ...

    def has_power_calibration(self) -> bool: ...

    def has_ap_calibration(self) -> bool: ...

    def has_av_calibration(self) -> bool: ...

    def has_sp_calibration(self) -> bool: ...

    def has_sv_calibration(self) -> bool: ...

    def get_power_calibration(self) -> AmplitudeCalibration: ...

    def get_ap_calibration(self) -> AmplitudeCalibration: ...

    def get_av_calibration(self) -> AmplitudeCalibration: ...

    def get_sp_calibration(self) -> AmplitudeCalibration: ...

    def get_sv_calibration(self) -> AmplitudeCalibration: ...

    def set_power_calibration(self, calibration: AmplitudeCalibration) -> None: ...

    def set_ap_calibration(self, calibration: AmplitudeCalibration) -> None: ...

    def set_av_calibration(self, calibration: AmplitudeCalibration) -> None: ...

    def set_sp_calibration(self, calibration: AmplitudeCalibration) -> None: ...

    def set_sv_calibration(self, calibration: AmplitudeCalibration) -> None: ...

    def check_initialized(self) -> None: ...

    def check_modifying_base_calibration_allowed(self) -> None: ...

    def __eq__(self, other: WaterColumnCalibration) -> bool: ...

    def copy(self) -> WaterColumnCalibration:
        """return a copy using the c++ default copy constructor"""

    def __copy__(self) -> WaterColumnCalibration: ...

    def __deepcopy__(self, arg: dict, /) -> WaterColumnCalibration: ...

    def to_binary(self, resize_buffer: bool = True) -> bytes:
        """convert object to bytearray"""

    @staticmethod
    def from_binary(buffer: bytes, check_buffer_is_read_completely: bool = True) -> WaterColumnCalibration:
        """create T_CLASS object from bytearray"""

    def __getstate__(self) -> bytes: ...

    def __setstate__(self, arg: bytes, /) -> None: ...

    def __hash__(self) -> int:
        """hash function implemented using binary_hash"""

    def hash(self) -> int:
        """hash function implemented using binary_hash"""

    def __str__(self) -> str:
        """Return object information as string"""

    def __repr__(self) -> str:
        """Return object information as string"""

    def info_string(self, float_precision: int = 3, superscript_exponents: bool = True) -> str:
        """Return object information as string"""

    def print(self, float_precision: int = 3, superscript_exponents: bool = True) -> None:
        """Print object information"""

    @overload
    def apply_beam_sample_correction_power(self, wci: Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_power(self, wci: Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], mp_cores: int = 1) -> Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_rp(self, wci: Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_rp(self, wci: Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], mp_cores: int = 1) -> Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_rv(self, wci: Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_rv(self, wci: Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], mp_cores: int = 1) -> Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_pp(self, wci: Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_pp(self, wci: Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], mp_cores: int = 1) -> Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_pv(self, wci: Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_pv(self, wci: Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], mp_cores: int = 1) -> Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_ap(self, wci: Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_ap(self, wci: Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], mp_cores: int = 1) -> Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_av(self, wci: Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_av(self, wci: Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], mp_cores: int = 1) -> Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_sv(self, wci: Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_sv(self, wci: Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], mp_cores: int = 1) -> Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_sp(self, wci: Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_sp(self, wci: Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], mp_cores: int = 1) -> Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_pp_per_beam(self, wci: Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], absorption_db_m_per_beam: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_pp_per_beam(self, wci: Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], absorption_db_m_per_beam: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], mp_cores: int = 1) -> Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')]:
        """Apply pp calibration with per-beam absorption coefficients."""

    @overload
    def apply_beam_sample_correction_pv_per_beam(self, wci: Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], absorption_db_m_per_beam: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_pv_per_beam(self, wci: Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], absorption_db_m_per_beam: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], mp_cores: int = 1) -> Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')]:
        """Apply pv calibration with per-beam absorption coefficients."""

    @overload
    def apply_beam_sample_correction_ap_per_beam(self, wci: Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], absorption_db_m_per_beam: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_ap_per_beam(self, wci: Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], absorption_db_m_per_beam: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], mp_cores: int = 1) -> Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')]:
        """Apply ap calibration with per-beam absorption coefficients."""

    @overload
    def apply_beam_sample_correction_av_per_beam(self, wci: Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], absorption_db_m_per_beam: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_av_per_beam(self, wci: Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], absorption_db_m_per_beam: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], mp_cores: int = 1) -> Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')]:
        """Apply av calibration with per-beam absorption coefficients."""

    @overload
    def apply_beam_sample_correction_sp_per_beam(self, wci: Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], absorption_db_m_per_beam: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_sp_per_beam(self, wci: Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], absorption_db_m_per_beam: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], mp_cores: int = 1) -> Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')]:
        """Apply sp calibration with per-beam absorption coefficients."""

    @overload
    def apply_beam_sample_correction_sv_per_beam(self, wci: Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], absorption_db_m_per_beam: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_sv_per_beam(self, wci: Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], absorption_db_m_per_beam: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], mp_cores: int = 1) -> Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')]:
        """Apply sv calibration with per-beam absorption coefficients."""

class MultiSectorWaterColumnCalibration_flyweight:
    """Flyweight wrapper around the MultiSectorCalibration class."""

    def __init__(self, other: MultiSectorWaterColumnCalibration) -> None:
        """Create a flyweight from a MultiSectorCalibration object."""

    def get(self) -> MultiSectorWaterColumnCalibration:
        """Get the underlying T_MultiSectorCalibration object."""

class MultiSectorWaterColumnCalibration:
    @overload
    def __init__(self) -> None: ...

    @overload
    def __init__(self, calibration_per_sector: Sequence[WaterColumnCalibration]) -> None: ...

    @overload
    def __init__(self, other: MultiSectorWaterColumnCalibration) -> None: ...

    def has_power_calibration(self) -> bool: ...

    def has_ap_calibration(self) -> bool: ...

    def has_av_calibration(self) -> bool: ...

    def has_sp_calibration(self) -> bool: ...

    def has_sv_calibration(self) -> bool: ...

    def has_valid_absorption_db_m(self) -> bool: ...

    def get_number_of_sectors(self) -> int: ...

    def __len__(self) -> int: ...

    def get_calibrations(self) -> list[WaterColumnCalibration]: ...

    def pre_hashed(self) -> MultiSectorWaterColumnCalibration_flyweight:
        """
        Return this class as a flyweight with computed hash. This faster when updating the ping calibration.
        """

    def __eq__(self, other: MultiSectorWaterColumnCalibration) -> bool: ...

    def copy(self) -> MultiSectorWaterColumnCalibration:
        """return a copy using the c++ default copy constructor"""

    def __copy__(self) -> MultiSectorWaterColumnCalibration: ...

    def __deepcopy__(self, arg: dict, /) -> MultiSectorWaterColumnCalibration: ...

    def to_binary(self, resize_buffer: bool = True) -> bytes:
        """convert object to bytearray"""

    @staticmethod
    def from_binary(buffer: bytes, check_buffer_is_read_completely: bool = True) -> MultiSectorWaterColumnCalibration:
        """create T_CLASS object from bytearray"""

    def __getstate__(self) -> bytes: ...

    def __setstate__(self, arg: bytes, /) -> None: ...

    def __hash__(self) -> int:
        """hash function implemented using binary_hash"""

    def hash(self) -> int:
        """hash function implemented using binary_hash"""

    def __str__(self) -> str:
        """Return object information as string"""

    def __repr__(self) -> str:
        """Return object information as string"""

    def info_string(self, float_precision: int = 3, superscript_exponents: bool = True) -> str:
        """Return object information as string"""

    def print(self, float_precision: int = 3, superscript_exponents: bool = True) -> None:
        """Print object information"""

    @overload
    def apply_beam_sample_correction_power(self, wci: Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], beam_numbers_per_tx_sector: Sequence[Sequence[int]], mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_power(self, wci: Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], beam_numbers_per_tx_sector: Sequence[Sequence[int]], mp_cores: int = 1) -> Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_pp(self, wci: Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], beam_numbers_per_tx_sector: Sequence[Sequence[int]], mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_pp(self, wci: Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], beam_numbers_per_tx_sector: Sequence[Sequence[int]], mp_cores: int = 1) -> Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_pv(self, wci: Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], beam_numbers_per_tx_sector: Sequence[Sequence[int]], mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_pv(self, wci: Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], beam_numbers_per_tx_sector: Sequence[Sequence[int]], mp_cores: int = 1) -> Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_ap(self, wci: Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], beam_numbers_per_tx_sector: Sequence[Sequence[int]], mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_ap(self, wci: Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], beam_numbers_per_tx_sector: Sequence[Sequence[int]], mp_cores: int = 1) -> Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_av(self, wci: Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], beam_numbers_per_tx_sector: Sequence[Sequence[int]], mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_av(self, wci: Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], beam_numbers_per_tx_sector: Sequence[Sequence[int]], mp_cores: int = 1) -> Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_sp(self, wci: Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], beam_numbers_per_tx_sector: Sequence[Sequence[int]], mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_sp(self, wci: Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], beam_numbers_per_tx_sector: Sequence[Sequence[int]], mp_cores: int = 1) -> Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_sv(self, wci: Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], beam_numbers_per_tx_sector: Sequence[Sequence[int]], mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_sv(self, wci: Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], beam_numbers_per_tx_sector: Sequence[Sequence[int]], mp_cores: int = 1) -> Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')]: ...

    @overload
    def inplace_beam_sample_correction_av(self, wci: Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], beam_numbers_per_tx_sector: Sequence[Sequence[int]], mp_cores: int = 1) -> None: ...

    @overload
    def inplace_beam_sample_correction_av(self, wci: Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], beam_numbers_per_tx_sector: Sequence[Sequence[int]], mp_cores: int = 1) -> None: ...

    @overload
    def apply_beam_sample_correction_pp_per_beam(self, wci: Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], absorption_db_m_per_beam: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], beam_numbers_per_tx_sector: Sequence[Sequence[int]], mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_pp_per_beam(self, wci: Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], absorption_db_m_per_beam: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], beam_numbers_per_tx_sector: Sequence[Sequence[int]], mp_cores: int = 1) -> Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')]:
        """Apply pp calibration with per-beam absorption coefficients."""

    @overload
    def apply_beam_sample_correction_pv_per_beam(self, wci: Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], absorption_db_m_per_beam: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], beam_numbers_per_tx_sector: Sequence[Sequence[int]], mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_pv_per_beam(self, wci: Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], absorption_db_m_per_beam: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], beam_numbers_per_tx_sector: Sequence[Sequence[int]], mp_cores: int = 1) -> Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')]:
        """Apply pv calibration with per-beam absorption coefficients."""

    @overload
    def apply_beam_sample_correction_ap_per_beam(self, wci: Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], absorption_db_m_per_beam: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], beam_numbers_per_tx_sector: Sequence[Sequence[int]], mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_ap_per_beam(self, wci: Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], absorption_db_m_per_beam: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], beam_numbers_per_tx_sector: Sequence[Sequence[int]], mp_cores: int = 1) -> Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')]:
        """Apply ap calibration with per-beam absorption coefficients."""

    @overload
    def apply_beam_sample_correction_av_per_beam(self, wci: Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], absorption_db_m_per_beam: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], beam_numbers_per_tx_sector: Sequence[Sequence[int]], mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_av_per_beam(self, wci: Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], absorption_db_m_per_beam: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], beam_numbers_per_tx_sector: Sequence[Sequence[int]], mp_cores: int = 1) -> Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')]:
        """Apply av calibration with per-beam absorption coefficients."""

    @overload
    def apply_beam_sample_correction_sp_per_beam(self, wci: Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], absorption_db_m_per_beam: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], beam_numbers_per_tx_sector: Sequence[Sequence[int]], mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_sp_per_beam(self, wci: Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], absorption_db_m_per_beam: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], beam_numbers_per_tx_sector: Sequence[Sequence[int]], mp_cores: int = 1) -> Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')]:
        """Apply sp calibration with per-beam absorption coefficients."""

    @overload
    def apply_beam_sample_correction_sv_per_beam(self, wci: Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], absorption_db_m_per_beam: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], beam_numbers_per_tx_sector: Sequence[Sequence[int]], mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')]: ...

    @overload
    def apply_beam_sample_correction_sv_per_beam(self, wci: Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], absorption_db_m_per_beam: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], beam_numbers_per_tx_sector: Sequence[Sequence[int]], mp_cores: int = 1) -> Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')]:
        """Apply sv calibration with per-beam absorption coefficients."""

    @overload
    def inplace_beam_sample_correction_av_per_beam(self, wci: Annotated[NDArray[numpy.float32], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], absorption_db_m_per_beam: Annotated[NDArray[numpy.float32], dict(shape=(None,), order='C')], beam_numbers_per_tx_sector: Sequence[Sequence[int]], mp_cores: int = 1) -> None: ...

    @overload
    def inplace_beam_sample_correction_av_per_beam(self, wci: Annotated[NDArray[numpy.float64], dict(shape=(None, None), order='C')], beam_angles: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], ranges: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], absorption_db_m_per_beam: Annotated[NDArray[numpy.float64], dict(shape=(None,), order='C')], beam_numbers_per_tx_sector: Sequence[Sequence[int]], mp_cores: int = 1) -> None:
        """Inplace apply av calibration with per-beam absorption coefficients."""

class PingInfo:
    """
    Per-ping meta information shared between a ping and its
    bottom/watercolumn sub-objects.

    PingInfo stores the information that is identical for a ping and its
    I_PingBottom / I_PingWatercolumn (channel id, timestamp, sensor
    configuration and navigation interpolator). An I_Ping creates one
    PingInfo and hands the same shared pointer to its bottom and
    watercolumn (done by the echosounder ping implementations) so that the
    sub-objects can access the sensor configuration / navigation /
    geolocation without going back through the owning ping.

    Memory layout: a single flyweight for the (deduplicated) string
    metadata plus the (already deduplicated) sensor configuration and
    navigation interpolator flyweights and the per-ping timestamp.
    """

    def __init__(self) -> None: ...

    def has_timestamp(self) -> bool: ...

    def get_timestamp(self) -> float: ...

    def set_timestamp(self, timestamp: float) -> None: ...

    def has_datetime(self) -> bool:
        """
        Return true if the timestamp is available that can be converted to a datetime
        """

    def get_datetime(self, timezone_offset_hours: float = 0.0) -> object:
        """Return the timestamp as datetime object"""

    def set_datetime(self, datetime: object) -> None:
        """Set the timestamp using a datetime object"""

    def has_channel_id(self) -> bool: ...

    def get_channel_id(self) -> str: ...

    def set_channel_id(self, channel_id: str) -> None: ...

    def set_data(self, channel_id: str, sensor_configuration: themachinethatgoesping.navigation_nanopy.SensorConfiguration, navigation_interpolator_latlon: themachinethatgoesping.navigation_nanopy.NavigationInterpolatorLatLon) -> None:
        """
        Set channel id, sensor configuration and navigation interpolator at
        once.

        This is the setter that should be used during initialization. The
        sensor configuration and the navigation interpolator are passed as
        flyweights so that no hashes have to be recomputed.

        Args:
            channel_id: channel id of the transducer
            sensor_configuration: sensor configuration flyweight
            navigation_interpolator_latlon: navigation interpolator flyweight
        """

    def has_sensor_configuration(self) -> bool: ...

    def get_sensor_configuration(self) -> themachinethatgoesping.navigation_nanopy.SensorConfiguration: ...

    def get_sensor_configuration_base_hash(self) -> int:
        """
        Returns the hash of the base sensor configuration.

        This hash can be used to get the correct navigation interpolator from
        the navigation_data_interface. Note: This function is for testing and
        finding errors. It is rather slow.

        Returns:
            uint64_t
        """

    def set_sensor_configuration(self, sensor_configuration: themachinethatgoesping.navigation_nanopy.SensorConfiguration) -> None: ...

    def has_navigation_interpolator_latlon(self) -> bool: ...

    def get_navigation_interpolator_latlon(self) -> themachinethatgoesping.navigation_nanopy.NavigationInterpolatorLatLon: ...

    def set_navigation_interpolator_latlon(self, navigation_interpolator_latlon: themachinethatgoesping.navigation_nanopy.NavigationInterpolatorLatLon) -> None: ...

    def has_sensor_data_latlon(self) -> bool: ...

    def get_sensor_data_latlon(self, timestamp: float = 0.0) -> themachinethatgoesping.navigation_nanopy.datastructures.SensordataLatLon:
        """
        Interpolated sensor data (attitude/navigation) for this ping.

        Args:
            timestamp: time offset in seconds relative to the ping timestamp
                       (0 = ping time)
        """

    def has_geolocation(self) -> bool: ...

    def get_geolocation(self, target_id: str | None = None) -> themachinethatgoesping.navigation_nanopy.datastructures.GeolocationLatLon: ...

    def get_sensor_pose(self, target_id: str, reference_heading_in_degrees: float | None = None, subarray_id: str = '', subarray_pose: themachinethatgoesping.navigation_nanopy.datastructures.SensorPose | None = None) -> themachinethatgoesping.navigation_nanopy.datastructures.SensorPose:
        """
        Compute the pose (position + orientation) of a target for this ping.

        Args:
            target_id: name of the target (e.g. a transducer)
            reference_heading_in_degrees: heading removed from the pose
                                          (default: vessel heading at ping
                                          time)
            subarray_id: optional registered subarray offset of the target to
                         add
            subarray_pose: optional explicit subarray offset (overrides
                           subarray_id)
        """

    def get_sensor_poses(self, target_id: str, two_way_travel_times: Annotated[NDArray[numpy.float32], dict(order='C')], reference_heading_in_degrees: float | None = None, subarray_id: str = '', subarray_pose: themachinethatgoesping.navigation_nanopy.datastructures.SensorPose | None = None, mp_cores: int = 1) -> list[themachinethatgoesping.navigation_nanopy.datastructures.SensorPose]:
        """
        Compute target poses sampled at ping time + each two way travel time
        (receive poses).

        Args:
            target_id: name of the target (e.g. a transducer)
            two_way_travel_times: time offsets in seconds relative to the ping
                                  timestamp
            reference_heading_in_degrees: heading removed from the poses
                                          (default: vessel heading at ping
                                          time)
            subarray_id: optional registered subarray offset of the target to
                         add
            subarray_pose: optional explicit subarray offset (overrides
                           subarray_id)
            mp_cores: number of OpenMP threads to use
        """

    def copy(self) -> PingInfo:
        """return a copy using the c++ default copy constructor"""

    def __copy__(self) -> PingInfo: ...

    def __deepcopy__(self, arg: dict, /) -> PingInfo: ...

    def __str__(self) -> str:
        """Return object information as string"""

    def __repr__(self) -> str:
        """Return object information as string"""

    def info_string(self, float_precision: int = 3, superscript_exponents: bool = True) -> str:
        """Return object information as string"""

    def print(self, float_precision: int = 3, superscript_exponents: bool = True) -> None:
        """Print object information"""

class t_pingfeature(enum.Enum):
    timestamp = 0

    datetime = 1

    channel_id = 2

    sensor_configuration = 3

    navigation_interpolator_latlon = 4

    sensor_data_latlon = 5

    geolocation = 6

    ping_info = 7

    bottom = 9

    watercolumn = 10

    tx_signal_parameters_legacy = 11

    beam_numbers_per_tx_sector_legacy = 13

    beam_selection_all = 14

    number_of_beams_legacy = 15

    tx_sector_per_beam_legacy = 16

    number_of_tx_sectors_legacy = 12

    beam_crosstrack_angles_legacy = 17

    two_way_travel_times_legacy = 18

    xyz = 19

    ref_ping_timestamp = 20

    ref_pose = 21

    surface_sound_speed = 22

    sector_beam_numbers = 23

    sector_tx_time_delays = 24

    sector_tx_steering_angles = 25

    sector_tx_offsets = 26

    rx_offsets = 27

    number_of_soundings = 28

    soundings_two_way_travel_times = 29

    soundings_rx_steering_angles = 30

    soundings_sector_numbers = 31

    bottom_range_samples = 32

    amplitudes = 33

    ap = 38

    av = 39

    power = 40

    rp = 34

    rv = 35

    pp = 36

    pv = 37

    sp = 41

    sv = 42

    watercolumn_calibration = 43

    multisectorwatercolumn_calibration = 44

class o_pingfeature:
    """
    Helper class to convert between strings and enum values of type 't_pingfeature'
    """

    @overload
    def __init__(self, value: t_pingfeature = t_pingfeature.timestamp) -> None:
        """Construct from enum value"""

    @overload
    def __init__(self, value: str) -> None: ...

    @overload
    def __init__(self, value: int) -> None:
        """Construct from string"""

    @property
    def value(self) -> t_pingfeature:
        """enum value"""

    @value.setter
    def value(self, arg: t_pingfeature, /) -> None: ...

    __default_value__: Final[t_pingfeature] = ...
    """default enum value when constructing without arguments"""

    @overload
    def __eq__(self, arg: o_pingfeature, /) -> bool: ...

    @overload
    def __eq__(self, arg: t_pingfeature, /) -> bool: ...

    @overload
    def __eq__(self, arg: int, /) -> bool: ...

    @overload
    def __eq__(self, arg: str, /) -> bool: ...

    def copy(self) -> o_pingfeature:
        """return a copy using the c++ default copy constructor"""

    def __copy__(self) -> o_pingfeature: ...

    def __deepcopy__(self, arg: dict, /) -> o_pingfeature: ...

    def to_binary(self, resize_buffer: bool = True) -> bytes:
        """convert object to bytearray"""

    @staticmethod
    def from_binary(buffer: bytes, check_buffer_is_read_completely: bool = True) -> o_pingfeature:
        """create T_CLASS object from bytearray"""

    def __getstate__(self) -> bytes: ...

    def __setstate__(self, arg: bytes, /) -> None: ...

    def __hash__(self) -> int:
        """hash function implemented using binary_hash"""

    def hash(self) -> int:
        """hash function implemented using binary_hash"""

    def __str__(self) -> str:
        """Return the name of the enum value (safe for unregistered values)"""

    def __repr__(self) -> str:
        """Return object information as string"""

    def info_string(self, float_precision: int = 3, superscript_exponents: bool = True) -> str:
        """Return object information as string"""

    def print(self, float_precision: int = 3, superscript_exponents: bool = True) -> None:
        """Print object information"""

class I_PingCommon:
    def feature_string(self, available: bool = True, prefix: str = '') -> str:
        """
        Get a string of all registered features that are available or not
        available

        Args:
            available: if True (default) return available features, else
                       return not available features

        Returns:
            std::string
        """

    def feature_groups_string(self, available: bool = True, prefix: str = '') -> str:
        """
        Get a string of all registered feature groups that are available or
        not available

        Args:
            available: if True (default) return available features, else
                       return not available features

        Returns:
            std::string
        """

    @overload
    def has_any_of_features(self, feature_names: Sequence[o_pingfeature]) -> bool: ...

    @overload
    def has_any_of_features(self, feature_names: Sequence[str]) -> bool:
        """
        Check if any of the specified features is available

        Returns:
            true false
        """

    @overload
    def has_all_of_features(self, feature_names: Sequence[o_pingfeature]) -> bool: ...

    @overload
    def has_all_of_features(self, feature_names: Sequence[str]) -> bool:
        """
        Check if all of the specified features are available

        Returns:
            true false
        """

    def has_features(self) -> bool:
        """
        Check if any of the registered features is available

        Returns:
            true false
        """

    def has_primary_features(self) -> bool:
        """
        Check if any of the registered main features is available

        Returns:
            true false
        """

    def registered_features(self) -> str:
        """
        Get a string of all registered features for this ping class

        Returns:
            std::string
        """

    def primary_features(self) -> str:
        """
        Get a string of all registered primary features for this ping class

        Returns:
            std::string
        """

    @overload
    def has_feature(self, feature_name: o_pingfeature) -> bool: ...

    @overload
    def has_feature(self, feature_name: str) -> bool:
        """
        Check if any of the registered features is available

        Returns:
            true false
        """

    def available_features(self, available_available: bool = True) -> list[t_pingfeature]: ...

    def possible_features(self) -> list[t_pingfeature]: ...

    def available_feature_groups(self, available: bool = True) -> list[t_pingfeature]: ...

    def possible_feature_groups(self) -> list[t_pingfeature]: ...

    def load(self, force: bool = False) -> None: ...

    def release(self) -> None: ...

    def loaded(self) -> bool: ...

    def has_ping_info(self) -> bool:
        """
        Check if a PingInfo object is attached to this ping object.

        Returns:
            true if a PingInfo is attached, false otherwise
        """

    def get_ping_info(self) -> PingInfo:
        """
        Get the shared PingInfo object (channel id, timestamp, sensor
        configuration, navigation).

        Returns:
            const std::shared_ptr_PingInfo&
        """

    @property
    def ping_info(self) -> PingInfo:
        """
        Get the shared PingInfo object (channel id, timestamp, sensor
        configuration, navigation).

        Returns:
            const std::shared_ptr_PingInfo&
        """

    @overload
    def copy(self) -> I_PingCommon: ...

    @overload
    def copy(self) -> I_PingCommon:
        """return a copy using the c++ default copy constructor"""

    @overload
    def __copy__(self) -> I_PingCommon: ...

    @overload
    def __copy__(self) -> I_PingCommon: ...

    @overload
    def __deepcopy__(self, arg: dict, /) -> I_PingCommon: ...

    @overload
    def __deepcopy__(self, arg: dict, /) -> I_PingCommon: ...

    @overload
    def __str__(self) -> str: ...

    @overload
    def __str__(self) -> str:
        """Return object information as string"""

    @overload
    def __repr__(self) -> str: ...

    @overload
    def __repr__(self) -> str:
        """Return object information as string"""

    @overload
    def info_string(self, float_precision: int = 3, superscript_exponents: bool = True) -> str: ...

    @overload
    def info_string(self, float_precision: int = 3, superscript_exponents: bool = True) -> str:
        """Return object information as string"""

    @overload
    def print(self, float_precision: int = 3, superscript_exponents: bool = True) -> None: ...

    @overload
    def print(self, float_precision: int = 3, superscript_exponents: bool = True) -> None:
        """Print object information"""

class I_PingFileData:
    """
    Interface for raw ping data.

    This class defines an interface for raw ping data. It provides methods
    to access and manipulate the properties of the ping data, such as the
    name, file ping counter, primary file number, file numbers, primary
    file path, and file paths.

    The class also includes a nested exception class, `not_implemented`,
    which is thrown when a method is not implemented.

    The class provides a `__printer__` function for object printing, which
    can be used to print the properties of the ping data.
    """

    def get_file_numbers(self) -> list[int]:
        """
        Get the file numbers of the contained datagrams.

        Returns:
            std::vector_size_t The file numbers.

        Raises:
            not_implemented: Exception if not implemented.
        """

    def get_primary_file_path(self) -> str:
        """
        Get the primary file path of this ping.

        Returns:
            std::string The primary file path of this ping.

        Raises:
            not_implemented: Exception if not implemented.
        """

    def get_file_paths(self) -> list[str]:
        """
        Get the file paths.

        Returns:
            std::vector_std_string The file paths associated with the
            contained datagrams.

        Raises:
            not_implemented: Exception if not implemented.
        """

    def get_primary_file_nr(self) -> int:
        """
        Get the primary file number of this ping.

        Returns:
            size_t The primary file number.
        """

    def set_primary_file_nr(self, file_nr: int) -> None:
        """
        Set the primary file number for this ping.

        Args:
            primary_file_nr: The primary file number to set.
        """

    def get_file_ping_counter(self) -> int:
        """
        Get the file ping counter.

        Returns:
            size_t The file ping counter.
        """

    def set_file_ping_counter(self, file_ping_counter: int) -> None:
        """
        Set the file ping counter.

        Args:
            file_ping_counter: The file ping counter to set.
        """

    def copy(self) -> I_PingFileData:
        """return a copy using the c++ default copy constructor"""

    def __copy__(self) -> I_PingFileData: ...

    def __deepcopy__(self, arg: dict, /) -> I_PingFileData: ...

    def __str__(self) -> str:
        """Return object information as string"""

    def __repr__(self) -> str:
        """Return object information as string"""

    def info_string(self, float_precision: int = 3, superscript_exponents: bool = True) -> str:
        """Return object information as string"""

    def print(self, float_precision: int = 3, superscript_exponents: bool = True) -> None:
        """Print object information"""

class I_PingBottom(I_PingCommon):
    """Interface for all ping bottom detection functions"""

    def feature_string(self, available: bool = True, prefix: str = '') -> str:
        """
        Get a string of all registered features that are available or not
        available

        Args:
            available: if True (default) return available features, else
                       return not available features

        Returns:
            std::string
        """

    def feature_groups_string(self, available: bool = True, prefix: str = '') -> str:
        """
        Get a string of all registered feature groups that are available or
        not available

        Args:
            available: if True (default) return available features, else
                       return not available features

        Returns:
            std::string
        """

    @overload
    def has_any_of_features(self, feature_names: Sequence[o_pingfeature]) -> bool: ...

    @overload
    def has_any_of_features(self, feature_names: Sequence[str]) -> bool:
        """
        Check if any of the specified features is available

        Returns:
            true false
        """

    @overload
    def has_all_of_features(self, feature_names: Sequence[o_pingfeature]) -> bool: ...

    @overload
    def has_all_of_features(self, feature_names: Sequence[str]) -> bool:
        """
        Check if all of the specified features are available

        Returns:
            true false
        """

    def has_features(self) -> bool:
        """
        Check if any of the registered features is available

        Returns:
            true false
        """

    def has_primary_features(self) -> bool:
        """
        Check if any of the registered main features is available

        Returns:
            true false
        """

    def registered_features(self) -> str:
        """
        Get a string of all registered features for this ping class

        Returns:
            std::string
        """

    def primary_features(self) -> str:
        """
        Get a string of all registered primary features for this ping class

        Returns:
            std::string
        """

    @overload
    def has_feature(self, feature_name: o_pingfeature) -> bool: ...

    @overload
    def has_feature(self, feature_name: str) -> bool:
        """
        Check if any of the registered features is available

        Returns:
            true false
        """

    def available_features(self, available_available: bool = True) -> list[t_pingfeature]: ...

    def possible_features(self) -> list[t_pingfeature]: ...

    def available_feature_groups(self, available: bool = True) -> list[t_pingfeature]: ...

    def possible_feature_groups(self) -> list[t_pingfeature]: ...

    def load(self, force: bool = False) -> None: ...

    def release(self) -> None: ...

    def loaded(self) -> bool: ...

    def has_ping_info(self) -> bool:
        """
        Check if a PingInfo object is attached to this ping object.

        Returns:
            true if a PingInfo is attached, false otherwise
        """

    def get_ping_info(self) -> PingInfo:
        """
        Get the shared PingInfo object (channel id, timestamp, sensor
        configuration, navigation).

        Returns:
            const std::shared_ptr_PingInfo&
        """

    @property
    def ping_info(self) -> PingInfo:
        """
        Get the shared PingInfo object (channel id, timestamp, sensor
        configuration, navigation).

        Returns:
            const std::shared_ptr_PingInfo&
        """

    @overload
    def copy(self) -> I_PingBottom: ...

    @overload
    def copy(self) -> I_PingBottom:
        """return a copy using the c++ default copy constructor"""

    @overload
    def __copy__(self) -> I_PingBottom: ...

    @overload
    def __copy__(self) -> I_PingBottom: ...

    @overload
    def __deepcopy__(self, arg: dict, /) -> I_PingBottom: ...

    @overload
    def __deepcopy__(self, arg: dict, /) -> I_PingBottom: ...

    def __str__(self) -> str:
        """Return object information as string"""

    def __repr__(self) -> str:
        """Return object information as string"""

    def info_string(self, float_precision: int = 3, superscript_exponents: bool = True) -> str:
        """Return object information as string"""

    def print(self, float_precision: int = 3, superscript_exponents: bool = True) -> None:
        """Print object information"""

    def get_ref_ping_timestamp(self) -> float:
        """
        Reference ping time of the transmission (unix timestamp in seconds).

        Equal to the tx time for a single sector transmission.

        Returns:
            double
        """

    def has_datetime(self) -> bool:
        """
        Return true if the reference timestamp is available that can be converted to a datetime
        """

    def get_ref_datetime(self, timezone_offset_hours: float = 0.0) -> object:
        """Return the timestamp as datetime object"""

    def get_ref_pose(self) -> themachinethatgoesping.navigation_nanopy.datastructures.SensorPose:
        """
        Reference pose that soundings generated from this transmission are
        referenced to.

        Rotating/translating the soundings by this pose converts them into the
        world coordinate system.

        Returns:
            navigation::datastructures::SensorPose
        """

    def get_surface_sound_speed(self) -> float:
        """
        Sound speed at the transducer face (m/s), used to convert steering
        angles to directions.

        Returns:
            float
        """

    def get_sector_beam_numbers(self) -> Annotated[NDArray[numpy.uint64], dict(order='C')]:
        """
        Reference beam number for each transmit sector (length: number of
        sectors).

        Returns:
            xt::xtensor_size_t_1
        """

    def get_sector_tx_time_delays(self) -> Annotated[NDArray[numpy.float32], dict(order='C')]:
        """
        Transmit time delay of each sector relative to the reference ping time
        (s).

        Returns:
            xt::xtensor_float_1
        """

    def get_sector_tx_steering_angles(self) -> Annotated[NDArray[numpy.float32], dict(order='C')]:
        """
        Transmit steering angle of each sector (degrees).

        Returns:
            xt::xtensor_float_1
        """

    def get_sector_tx_offsets(self) -> list[themachinethatgoesping.navigation_nanopy.datastructures.SensorPose]:
        """
        Transmit transducer offset/pose for each sector.

        Returns:
            std::vector_navigation_datastructures_SensorPose
        """

    def get_rx_offsets(self) -> themachinethatgoesping.navigation_nanopy.datastructures.SensorPose:
        """
        Receive transducer offset/pose (common to all soundings of this
        transmission).

        Returns:
            navigation::datastructures::SensorPose
        """

    def get_number_of_sectors(self) -> int:
        """
        Number of transmit sectors in this transmission (derived from
        get_sector_beam_numbers).

        Returns:
            size_t
        """

    def get_sector_tx_times(self) -> Annotated[NDArray[numpy.float64], dict(order='C')]:
        """
        Absolute transmit time of each sector (derived: ref ping time + tx
        time delay).

        Returns:
            xt::xtensor_double_1
        """

    def get_number_of_soundings(self) -> int:
        """
        Number of soundings (beams) in this transmission.

        Returns:
            size_t
        """

    @overload
    def get_soundings_two_way_travel_times(self) -> Annotated[NDArray[numpy.float32], dict(order='C')]:
        """
        Two way travel time of all soundings (s).

        Returns:
            xt::xtensor_float_1
        """

    @overload
    def get_soundings_two_way_travel_times(self, beam_selection: themachinethatgoesping.algorithms_nanopy.pingtools.BeamSelection) -> Annotated[NDArray[numpy.float32], dict(order='C')]:
        """
        Two way travel time of the selected soundings (s).

        Args:
            bs: beam selection

        Returns:
            xt::xtensor_float_1
        """

    @overload
    def get_soundings_rx_steering_angles(self) -> Annotated[NDArray[numpy.float32], dict(order='C')]:
        """
        Receive steering angle of all soundings (degrees).

        Returns:
            xt::xtensor_float_1
        """

    @overload
    def get_soundings_rx_steering_angles(self, beam_selection: themachinethatgoesping.algorithms_nanopy.pingtools.BeamSelection) -> Annotated[NDArray[numpy.float32], dict(order='C')]:
        """
        Receive steering angle of the selected soundings (degrees).

        Args:
            bs: beam selection

        Returns:
            xt::xtensor_float_1
        """

    @overload
    def get_soundings_sector_numbers(self) -> Annotated[NDArray[numpy.uint64], dict(order='C')]:
        """
        Transmit sector number of all soundings (index into the per-sector
        arrays).

        Returns:
            xt::xtensor_size_t_1
        """

    @overload
    def get_soundings_sector_numbers(self, beam_selection: themachinethatgoesping.algorithms_nanopy.pingtools.BeamSelection) -> Annotated[NDArray[numpy.uint64], dict(order='C')]:
        """
        Transmit sector number of the selected soundings (index into the per-
        sector arrays).

        Args:
            bs: beam selection

        Returns:
            xt::xtensor_size_t_1
        """

    @overload
    def get_soundings_rx_times(self) -> Annotated[NDArray[numpy.float64], dict(order='C')]:
        """
        Absolute receive time of all soundings (derived: sector tx time + two
        way travel time).

        Returns:
            xt::xtensor_double_1
        """

    @overload
    def get_soundings_rx_times(self, beam_selection: themachinethatgoesping.algorithms_nanopy.pingtools.BeamSelection) -> Annotated[NDArray[numpy.float64], dict(order='C')]:
        """
        Absolute receive time of the selected soundings (derived).

        Args:
            bs: beam selection

        Returns:
            xt::xtensor_double_1
        """

    @overload
    def get_beam_numbers_per_tx_sector(self) -> list[list[int]]:
        """
        Beam (sounding) indices grouped by their transmit sector number.

        Returns:
            std::vector_std_vector<size_t> (outer index: sector number)
        """

    @overload
    def get_beam_numbers_per_tx_sector(self, beam_selection: themachinethatgoesping.algorithms_nanopy.pingtools.BeamSelection) -> list[list[int]]:
        """
        Beam (sounding) indices of the selection grouped by their transmit
        sector number.

        Args:
            bs: beam selection

        Returns:
            std::vector_std_vector<size_t> (outer index: sector number)
        """

    def has_ref_ping_timestamp(self) -> bool: ...

    def has_ref_pose(self) -> bool: ...

    def has_surface_sound_speed(self) -> bool: ...

    def has_sector_beam_numbers(self) -> bool: ...

    def has_sector_tx_time_delays(self) -> bool: ...

    def has_sector_tx_steering_angles(self) -> bool: ...

    def has_sector_tx_offsets(self) -> bool: ...

    def has_rx_offsets(self) -> bool: ...

    def has_number_of_soundings(self) -> bool: ...

    def has_soundings_two_way_travel_times(self) -> bool: ...

    def has_soundings_rx_steering_angles(self) -> bool: ...

    def has_soundings_sector_numbers(self) -> bool: ...

    def get_mbesrawdetectioninfos(self) -> themachinethatgoesping.algorithms_nanopy.geoprocessing.raytracers2.I_MBESRawDetectionInfos:
        """
        Return a reference to this object as the abstract
        I_MBESRawDetectionInfos interface.

        No data is copied; the (virtual) getters stay connected to the
        concrete class.

        Returns:
            I_MBESRawDetectionInfos&
        """

    def get_mbesrawdetectiondata(self) -> themachinethatgoesping.algorithms_nanopy.geoprocessing.raytracers2.MBESRawDetectionData:
        """
        Copy the raw detection information into an owning MBESRawDetectionData
        object.

        Throws (clear exception) if any required getter is not implemented.

        Returns:
            MBESRawDetectionData
        """

    def has_tx_signal_parameters_legacy(self) -> bool: ...

    def has_number_of_tx_sectors_legacy(self) -> bool: ...

    def has_beam_numbers_per_tx_sector_legacy(self) -> bool: ...

    def has_beam_selection_all(self) -> bool: ...

    def has_number_of_beams_legacy(self) -> bool: ...

    def has_tx_sector_per_beam_legacy(self) -> bool: ...

    def get_tx_signal_parameters_legacy(self) -> list[themachinethatgoesping.algorithms_nanopy.signalprocessing.datastructures.CWSignalParameters | themachinethatgoesping.algorithms_nanopy.signalprocessing.datastructures.FMSignalParameters | themachinethatgoesping.algorithms_nanopy.signalprocessing.datastructures.GenericSignalParameters]: ...

    def get_number_of_tx_sectors_legacy(self) -> int: ...

    @overload
    def get_tx_sector_per_beam_legacy(self) -> Annotated[NDArray[numpy.uint64], dict(order='C')]: ...

    @overload
    def get_tx_sector_per_beam_legacy(self, beam_selection: themachinethatgoesping.algorithms_nanopy.pingtools.BeamSelection) -> Annotated[NDArray[numpy.uint64], dict(order='C')]: ...

    @overload
    def get_beam_numbers_per_tx_sector_legacy(self) -> list[list[int]]: ...

    @overload
    def get_beam_numbers_per_tx_sector_legacy(self, beam_selection: themachinethatgoesping.algorithms_nanopy.pingtools.BeamSelection) -> list[list[int]]: ...

    def get_beam_selection_all(self) -> themachinethatgoesping.algorithms_nanopy.pingtools.BeamSelection: ...

    def get_number_of_beams_legacy(self) -> int: ...

    @overload
    def get_beam_crosstrack_angles_legacy(self) -> Annotated[NDArray[numpy.float32], dict(order='C')]: ...

    @overload
    def get_beam_crosstrack_angles_legacy(self, beam_selection: themachinethatgoesping.algorithms_nanopy.pingtools.BeamSelection) -> Annotated[NDArray[numpy.float32], dict(order='C')]: ...

    def has_beam_crosstrack_angles_legacy(self) -> bool: ...

    def has_xyz(self) -> bool: ...

    def has_two_way_travel_times_legacy(self) -> bool: ...

    @overload
    def get_xyz(self) -> themachinethatgoesping.algorithms_nanopy.geoprocessing.datastructures.XYZ_1: ...

    @overload
    def get_xyz(self, beam_selection: themachinethatgoesping.algorithms_nanopy.pingtools.BeamSelection) -> themachinethatgoesping.algorithms_nanopy.geoprocessing.datastructures.XYZ_1: ...

    @overload
    def get_bottom_z(self) -> float: ...

    @overload
    def get_bottom_z(self, beam_selection: themachinethatgoesping.algorithms_nanopy.pingtools.BeamSelection) -> float: ...

    @overload
    def get_two_way_travel_times_legacy(self) -> Annotated[NDArray[numpy.float32], dict(order='C')]: ...

    @overload
    def get_two_way_travel_times_legacy(self, beam_selection: themachinethatgoesping.algorithms_nanopy.pingtools.BeamSelection) -> Annotated[NDArray[numpy.float32], dict(order='C')]: ...

class I_PingWatercolumn(I_PingCommon):
    """
    Interface for all ping watercolumn functions



    Interface for watercolumn ping data.

    This class represents an interface for accessing watercolumn ping
    data. It inherits from the I_PingCommon class and provides additional
    functions and variables specific to watercolumn pings.
    """

    def feature_string(self, available: bool = True, prefix: str = '') -> str:
        """
        Get a string of all registered features that are available or not
        available

        Args:
            available: if True (default) return available features, else
                       return not available features

        Returns:
            std::string
        """

    def feature_groups_string(self, available: bool = True, prefix: str = '') -> str:
        """
        Get a string of all registered feature groups that are available or
        not available

        Args:
            available: if True (default) return available features, else
                       return not available features

        Returns:
            std::string
        """

    @overload
    def has_any_of_features(self, feature_names: Sequence[o_pingfeature]) -> bool: ...

    @overload
    def has_any_of_features(self, feature_names: Sequence[str]) -> bool:
        """
        Check if any of the specified features is available

        Returns:
            true false
        """

    @overload
    def has_all_of_features(self, feature_names: Sequence[o_pingfeature]) -> bool: ...

    @overload
    def has_all_of_features(self, feature_names: Sequence[str]) -> bool:
        """
        Check if all of the specified features are available

        Returns:
            true false
        """

    def has_features(self) -> bool:
        """
        Check if any of the registered features is available

        Returns:
            true false
        """

    def has_primary_features(self) -> bool:
        """
        Check if any of the registered main features is available

        Returns:
            true false
        """

    def registered_features(self) -> str:
        """
        Get a string of all registered features for this ping class

        Returns:
            std::string
        """

    def primary_features(self) -> str:
        """
        Get a string of all registered primary features for this ping class

        Returns:
            std::string
        """

    @overload
    def has_feature(self, feature_name: o_pingfeature) -> bool: ...

    @overload
    def has_feature(self, feature_name: str) -> bool:
        """
        Check if any of the registered features is available

        Returns:
            true false
        """

    def available_features(self, available_available: bool = True) -> list[t_pingfeature]: ...

    def possible_features(self) -> list[t_pingfeature]: ...

    def available_feature_groups(self, available: bool = True) -> list[t_pingfeature]: ...

    def possible_feature_groups(self) -> list[t_pingfeature]: ...

    def load(self, force: bool = False) -> None: ...

    def release(self) -> None: ...

    def loaded(self) -> bool: ...

    def has_ping_info(self) -> bool:
        """
        Check if a PingInfo object is attached to this ping object.

        Returns:
            true if a PingInfo is attached, false otherwise
        """

    def get_ping_info(self) -> PingInfo:
        """
        Get the shared PingInfo object (channel id, timestamp, sensor
        configuration, navigation).

        Returns:
            const std::shared_ptr_PingInfo&
        """

    @property
    def ping_info(self) -> PingInfo:
        """
        Get the shared PingInfo object (channel id, timestamp, sensor
        configuration, navigation).

        Returns:
            const std::shared_ptr_PingInfo&
        """

    @overload
    def copy(self) -> I_PingWatercolumn: ...

    @overload
    def copy(self) -> I_PingWatercolumn:
        """return a copy using the c++ default copy constructor"""

    @overload
    def __copy__(self) -> I_PingWatercolumn: ...

    @overload
    def __copy__(self) -> I_PingWatercolumn: ...

    @overload
    def __deepcopy__(self, arg: dict, /) -> I_PingWatercolumn: ...

    @overload
    def __deepcopy__(self, arg: dict, /) -> I_PingWatercolumn: ...

    def __str__(self) -> str:
        """Return object information as string"""

    def __repr__(self) -> str:
        """Return object information as string"""

    def info_string(self, float_precision: int = 3, superscript_exponents: bool = True) -> str:
        """Return object information as string"""

    def print(self, float_precision: int = 3, superscript_exponents: bool = True) -> None:
        """Print object information"""

    def get_ref_ping_timestamp(self) -> float:
        """
        Reference ping time of the transmission (unix timestamp in seconds).

        Equal to the tx time for a single sector transmission.

        Returns:
            double
        """

    def has_datetime(self) -> bool:
        """
        Return true if the reference timestamp is available that can be converted to a datetime
        """

    def get_ref_datetime(self, timezone_offset_hours: float = 0.0) -> object:
        """Return the timestamp as datetime object"""

    def get_ref_pose(self) -> themachinethatgoesping.navigation_nanopy.datastructures.SensorPose:
        """
        Reference pose that soundings generated from this transmission are
        referenced to.

        Rotating/translating the soundings by this pose converts them into the
        world coordinate system.

        Returns:
            navigation::datastructures::SensorPose
        """

    def get_surface_sound_speed(self) -> float:
        """
        Sound speed at the transducer face (m/s), used to convert steering
        angles to directions.

        Returns:
            float
        """

    def get_sector_beam_numbers(self) -> Annotated[NDArray[numpy.uint64], dict(order='C')]:
        """
        Reference beam number for each transmit sector (length: number of
        sectors).

        Returns:
            xt::xtensor_size_t_1
        """

    def get_sector_tx_time_delays(self) -> Annotated[NDArray[numpy.float32], dict(order='C')]:
        """
        Transmit time delay of each sector relative to the reference ping time
        (s).

        Returns:
            xt::xtensor_float_1
        """

    def get_sector_tx_steering_angles(self) -> Annotated[NDArray[numpy.float32], dict(order='C')]:
        """
        Transmit steering angle of each sector (degrees).

        Returns:
            xt::xtensor_float_1
        """

    def get_sector_tx_offsets(self) -> list[themachinethatgoesping.navigation_nanopy.datastructures.SensorPose]:
        """
        Transmit transducer offset/pose for each sector.

        Returns:
            std::vector_navigation_datastructures_SensorPose
        """

    def get_rx_offsets(self) -> themachinethatgoesping.navigation_nanopy.datastructures.SensorPose:
        """
        Receive transducer offset/pose (common to all soundings of this
        transmission).

        Returns:
            navigation::datastructures::SensorPose
        """

    def get_number_of_sectors(self) -> int:
        """
        Number of transmit sectors in this transmission (derived from
        get_sector_beam_numbers).

        Returns:
            size_t
        """

    def get_sector_tx_times(self) -> Annotated[NDArray[numpy.float64], dict(order='C')]:
        """
        Absolute transmit time of each sector (derived: ref ping time + tx
        time delay).

        Returns:
            xt::xtensor_double_1
        """

    def get_number_of_soundings(self) -> int:
        """
        Number of soundings (beams) in this transmission.

        Returns:
            size_t
        """

    @overload
    def get_soundings_two_way_travel_times(self) -> Annotated[NDArray[numpy.float32], dict(order='C')]:
        """
        Two way travel time of all soundings (s).

        Returns:
            xt::xtensor_float_1
        """

    @overload
    def get_soundings_two_way_travel_times(self, beam_selection: themachinethatgoesping.algorithms_nanopy.pingtools.BeamSelection) -> Annotated[NDArray[numpy.float32], dict(order='C')]:
        """
        Two way travel time of the selected soundings (s).

        Args:
            bs: beam selection

        Returns:
            xt::xtensor_float_1
        """

    @overload
    def get_soundings_rx_steering_angles(self) -> Annotated[NDArray[numpy.float32], dict(order='C')]:
        """
        Receive steering angle of all soundings (degrees).

        Returns:
            xt::xtensor_float_1
        """

    @overload
    def get_soundings_rx_steering_angles(self, beam_selection: themachinethatgoesping.algorithms_nanopy.pingtools.BeamSelection) -> Annotated[NDArray[numpy.float32], dict(order='C')]:
        """
        Receive steering angle of the selected soundings (degrees).

        Args:
            bs: beam selection

        Returns:
            xt::xtensor_float_1
        """

    @overload
    def get_soundings_sector_numbers(self) -> Annotated[NDArray[numpy.uint64], dict(order='C')]:
        """
        Transmit sector number of all soundings (index into the per-sector
        arrays).

        Returns:
            xt::xtensor_size_t_1
        """

    @overload
    def get_soundings_sector_numbers(self, beam_selection: themachinethatgoesping.algorithms_nanopy.pingtools.BeamSelection) -> Annotated[NDArray[numpy.uint64], dict(order='C')]:
        """
        Transmit sector number of the selected soundings (index into the per-
        sector arrays).

        Args:
            bs: beam selection

        Returns:
            xt::xtensor_size_t_1
        """

    @overload
    def get_soundings_rx_times(self) -> Annotated[NDArray[numpy.float64], dict(order='C')]:
        """
        Absolute receive time of all soundings (derived: sector tx time + two
        way travel time).

        Returns:
            xt::xtensor_double_1
        """

    @overload
    def get_soundings_rx_times(self, beam_selection: themachinethatgoesping.algorithms_nanopy.pingtools.BeamSelection) -> Annotated[NDArray[numpy.float64], dict(order='C')]:
        """
        Absolute receive time of the selected soundings (derived).

        Args:
            bs: beam selection

        Returns:
            xt::xtensor_double_1
        """

    @overload
    def get_beam_numbers_per_tx_sector(self) -> list[list[int]]:
        """
        Beam (sounding) indices grouped by their transmit sector number.

        Returns:
            std::vector_std_vector<size_t> (outer index: sector number)
        """

    @overload
    def get_beam_numbers_per_tx_sector(self, beam_selection: themachinethatgoesping.algorithms_nanopy.pingtools.BeamSelection) -> list[list[int]]:
        """
        Beam (sounding) indices of the selection grouped by their transmit
        sector number.

        Args:
            bs: beam selection

        Returns:
            std::vector_std_vector<size_t> (outer index: sector number)
        """

    def has_ref_ping_timestamp(self) -> bool: ...

    def has_ref_pose(self) -> bool: ...

    def has_surface_sound_speed(self) -> bool: ...

    def has_sector_beam_numbers(self) -> bool: ...

    def has_sector_tx_time_delays(self) -> bool: ...

    def has_sector_tx_steering_angles(self) -> bool: ...

    def has_sector_tx_offsets(self) -> bool: ...

    def has_rx_offsets(self) -> bool: ...

    def has_number_of_soundings(self) -> bool: ...

    def has_soundings_two_way_travel_times(self) -> bool: ...

    def has_soundings_rx_steering_angles(self) -> bool: ...

    def has_soundings_sector_numbers(self) -> bool: ...

    def get_mbesrawdetectioninfos(self) -> themachinethatgoesping.algorithms_nanopy.geoprocessing.raytracers2.I_MBESRawDetectionInfos:
        """
        Return a reference to this object as the abstract
        I_MBESRawDetectionInfos interface.

        No data is copied; the (virtual) getters stay connected to the
        concrete class.

        Returns:
            I_MBESRawDetectionInfos&
        """

    def get_mbesrawdetectiondata(self) -> themachinethatgoesping.algorithms_nanopy.geoprocessing.raytracers2.MBESRawDetectionData:
        """
        Copy the raw detection information into an owning MBESRawDetectionData
        object.

        Throws (clear exception) if any required getter is not implemented.

        Returns:
            MBESRawDetectionData
        """

    def has_tx_signal_parameters_legacy(self) -> bool: ...

    def has_number_of_tx_sectors_legacy(self) -> bool: ...

    def has_beam_numbers_per_tx_sector_legacy(self) -> bool: ...

    def has_beam_selection_all(self) -> bool: ...

    def has_number_of_beams_legacy(self) -> bool: ...

    def has_tx_sector_per_beam_legacy(self) -> bool: ...

    def get_tx_signal_parameters_legacy(self) -> list[themachinethatgoesping.algorithms_nanopy.signalprocessing.datastructures.CWSignalParameters | themachinethatgoesping.algorithms_nanopy.signalprocessing.datastructures.FMSignalParameters | themachinethatgoesping.algorithms_nanopy.signalprocessing.datastructures.GenericSignalParameters]: ...

    def get_number_of_tx_sectors_legacy(self) -> int: ...

    @overload
    def get_watercolumn_calibration(self) -> WaterColumnCalibration: ...

    @overload
    def get_watercolumn_calibration(self, sector_nr: int) -> WaterColumnCalibration: ...

    def get_multisectorwatercolumn_calibration(self) -> "themachinethatgoesping::pingprocessing::datatypes::calibration::I_MultiSectorCalibration": ...

    def get_beam_selection_all(self) -> themachinethatgoesping.algorithms_nanopy.pingtools.BeamSelection: ...

    def get_number_of_beams_legacy(self) -> int: ...

    @overload
    def get_beam_crosstrack_angles_legacy(self) -> Annotated[NDArray[numpy.float32], dict(order='C')]: ...

    @overload
    def get_beam_crosstrack_angles_legacy(self, beam_selection: themachinethatgoesping.algorithms_nanopy.pingtools.BeamSelection) -> Annotated[NDArray[numpy.float32], dict(order='C')]: ...

    def has_beam_crosstrack_angles_in_world_frame(self) -> bool:
        """
        Returns true if get_beam_crosstrack_angles_legacy() produces gravity-
        referenced (world-frame) angles. When false (default), angles are in
        the vessel/transducer frame and the raytracer must apply the sensor
        orientation (roll/pitch) to convert to world-frame.
        """

    @overload
    def get_beam_alongtrack_angles(self) -> Annotated[NDArray[numpy.float32], dict(order='C')]: ...

    @overload
    def get_beam_alongtrack_angles(self, beam_selection: themachinethatgoesping.algorithms_nanopy.pingtools.BeamSelection) -> Annotated[NDArray[numpy.float32], dict(order='C')]: ...

    def get_beam_sample_selection_all(self) -> themachinethatgoesping.algorithms_nanopy.pingtools.BeamSampleSelection: ...

    def get_first_sample_offset_per_beam(self) -> Annotated[NDArray[numpy.uint32], dict(order='C')]: ...

    @overload
    def get_number_of_samples_per_beam(self) -> Annotated[NDArray[numpy.uint32], dict(order='C')]: ...

    @overload
    def get_number_of_samples_per_beam(self, beam_selection: themachinethatgoesping.algorithms_nanopy.pingtools.BeamSelection) -> Annotated[NDArray[numpy.uint32], dict(order='C')]: ...

    @overload
    def get_tx_sector_per_beam_legacy(self) -> Annotated[NDArray[numpy.uint64], dict(order='C')]: ...

    @overload
    def get_tx_sector_per_beam_legacy(self, beam_selection: themachinethatgoesping.algorithms_nanopy.pingtools.BeamSelection) -> Annotated[NDArray[numpy.uint64], dict(order='C')]: ...

    @overload
    def get_beam_numbers_per_tx_sector_legacy(self) -> list[list[int]]: ...

    @overload
    def get_beam_numbers_per_tx_sector_legacy(self, beam_selection: themachinethatgoesping.algorithms_nanopy.pingtools.BeamSelection) -> list[list[int]]: ...

    @overload
    def get_approximate_ranges(self) -> Annotated[NDArray[numpy.float32], dict(order='C')]: ...

    @overload
    def get_approximate_ranges(self, beam_sample_selection: themachinethatgoesping.algorithms_nanopy.pingtools.BeamSampleSelection) -> Annotated[NDArray[numpy.float32], dict(order='C')]: ...

    def get_sound_speed_at_transducer_legacy(self) -> float: ...

    def get_sample_interval(self) -> float: ...

    def has_amplitudes(self) -> bool: ...

    def has_ap(self) -> bool: ...

    def has_av(self) -> bool: ...

    def has_power(self) -> bool: ...

    def has_rp(self) -> bool: ...

    def has_rv(self) -> bool: ...

    def has_pp(self) -> bool: ...

    def has_pv(self) -> bool: ...

    def has_sp(self) -> bool: ...

    def has_sv(self) -> bool: ...

    def has_watercolumn_calibration(self) -> bool: ...

    def has_multisectorwatercolumn_calibration(self) -> bool: ...

    @overload
    def get_amplitudes(self, mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(order='C')]: ...

    @overload
    def get_amplitudes(self, beam_selection: themachinethatgoesping.algorithms_nanopy.pingtools.BeamSampleSelection, mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(order='C')]: ...

    @overload
    def get_rp(self, mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(order='C')]: ...

    @overload
    def get_rp(self, beam_selection: themachinethatgoesping.algorithms_nanopy.pingtools.BeamSampleSelection, mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(order='C')]: ...

    @overload
    def get_rv(self, mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(order='C')]: ...

    @overload
    def get_rv(self, beam_selection: themachinethatgoesping.algorithms_nanopy.pingtools.BeamSampleSelection, mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(order='C')]: ...

    @overload
    def get_pp(self, mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(order='C')]: ...

    @overload
    def get_pp(self, beam_selection: themachinethatgoesping.algorithms_nanopy.pingtools.BeamSampleSelection, mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(order='C')]: ...

    @overload
    def get_pv(self, mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(order='C')]: ...

    @overload
    def get_pv(self, beam_selection: themachinethatgoesping.algorithms_nanopy.pingtools.BeamSampleSelection, mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(order='C')]: ...

    @overload
    def get_ap(self, mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(order='C')]: ...

    @overload
    def get_ap(self, beam_selection: themachinethatgoesping.algorithms_nanopy.pingtools.BeamSampleSelection, mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(order='C')]: ...

    @overload
    def get_av(self, mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(order='C')]: ...

    @overload
    def get_av(self, beam_selection: themachinethatgoesping.algorithms_nanopy.pingtools.BeamSampleSelection, mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(order='C')]: ...

    @overload
    def get_power(self, mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(order='C')]: ...

    @overload
    def get_power(self, beam_selection: themachinethatgoesping.algorithms_nanopy.pingtools.BeamSampleSelection, mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(order='C')]: ...

    @overload
    def get_sp(self, mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(order='C')]: ...

    @overload
    def get_sp(self, beam_selection: themachinethatgoesping.algorithms_nanopy.pingtools.BeamSampleSelection, mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(order='C')]: ...

    @overload
    def get_sv(self, mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(order='C')]: ...

    @overload
    def get_sv(self, beam_selection: themachinethatgoesping.algorithms_nanopy.pingtools.BeamSampleSelection, mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(order='C')]: ...

    def has_bottom_range_samples(self) -> bool: ...

    @overload
    def get_bottom_range_samples(self) -> Annotated[NDArray[numpy.uint32], dict(order='C')]: ...

    @overload
    def get_bottom_range_samples(self, beam_selection: themachinethatgoesping.algorithms_nanopy.pingtools.BeamSelection) -> Annotated[NDArray[numpy.uint32], dict(order='C')]: ...

    @overload
    def get_minslant_sample_nr(self) -> int: ...

    @overload
    def get_minslant_sample_nr(self, beam_selection: themachinethatgoesping.algorithms_nanopy.pingtools.BeamSelection) -> int: ...

    @overload
    def get_wci_correction(self, calibration_type: o_calibration_type, calibration_base: o_calibration_type = t_calibration_type.power, mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(order='C')]: ...

    @overload
    def get_wci_correction(self, beam_sample_selection: themachinethatgoesping.algorithms_nanopy.pingtools.BeamSampleSelection, calibration_type: o_calibration_type, calibration_base: o_calibration_type = t_calibration_type.power, mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(order='C')]: ...

    @overload
    def get_wci(self, calibration_type: o_calibration_type, mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(order='C')]: ...

    @overload
    def get_wci(self, beam_sample_selection: themachinethatgoesping.algorithms_nanopy.pingtools.BeamSampleSelection, calibration_type: o_calibration_type, mp_cores: int = 1) -> Annotated[NDArray[numpy.float32], dict(order='C')]: ...

class I_Ping(I_PingCommon):
    """
    Interface for all ping objects.

    The channel id, timestamp, sensor configuration and navigation
    interpolator are stored in a shared PingInfo object
    (I_PingCommon::_ping_info). The accessors below are thin native
    wrappers that delegate to that PingInfo. The same PingInfo pointer is
    shared with the bottom() and watercolumn() sub-objects (done by the
    echosounder ping implementations), so they can access the same sensor
    configuration / navigation / geolocation.
    """

    def __init__(self) -> None: ...

    def feature_string(self, available: bool = True, prefix: str = '') -> str:
        """
        Get a string of all registered features that are available or not
        available

        Args:
            available: if True (default) return available features, else
                       return not available features

        Returns:
            std::string
        """

    def feature_groups_string(self, available: bool = True, prefix: str = '') -> str:
        """
        Get a string of all registered feature groups that are available or
        not available

        Args:
            available: if True (default) return available features, else
                       return not available features

        Returns:
            std::string
        """

    @overload
    def has_any_of_features(self, feature_names: Sequence[o_pingfeature]) -> bool: ...

    @overload
    def has_any_of_features(self, feature_names: Sequence[str]) -> bool:
        """
        Check if any of the specified features is available

        Returns:
            true false
        """

    @overload
    def has_all_of_features(self, feature_names: Sequence[o_pingfeature]) -> bool: ...

    @overload
    def has_all_of_features(self, feature_names: Sequence[str]) -> bool:
        """
        Check if all of the specified features are available

        Returns:
            true false
        """

    def has_features(self) -> bool:
        """
        Check if any of the registered features is available

        Returns:
            true false
        """

    def has_primary_features(self) -> bool:
        """
        Check if any of the registered main features is available

        Returns:
            true false
        """

    def registered_features(self) -> str:
        """
        Get a string of all registered features for this ping class

        Returns:
            std::string
        """

    def primary_features(self) -> str:
        """
        Get a string of all registered primary features for this ping class

        Returns:
            std::string
        """

    @overload
    def has_feature(self, feature_name: o_pingfeature) -> bool: ...

    @overload
    def has_feature(self, feature_name: str) -> bool:
        """
        Check if any of the registered features is available

        Returns:
            true false
        """

    def available_features(self, available_available: bool = True) -> list[t_pingfeature]: ...

    def possible_features(self) -> list[t_pingfeature]: ...

    def available_feature_groups(self, available: bool = True) -> list[t_pingfeature]: ...

    def possible_feature_groups(self) -> list[t_pingfeature]: ...

    def load(self, force: bool = False) -> None: ...

    def release(self) -> None: ...

    def loaded(self) -> bool: ...

    def has_ping_info(self) -> bool:
        """
        Check if a PingInfo object is attached to this ping object.

        Returns:
            true if a PingInfo is attached, false otherwise
        """

    def get_ping_info(self) -> PingInfo:
        """
        Get the shared PingInfo object (channel id, timestamp, sensor
        configuration, navigation).

        Returns:
            const std::shared_ptr_PingInfo&
        """

    @property
    def ping_info(self) -> PingInfo:
        """
        Get the shared PingInfo object (channel id, timestamp, sensor
        configuration, navigation).

        Returns:
            const std::shared_ptr_PingInfo&
        """

    @overload
    def copy(self) -> I_Ping: ...

    @overload
    def copy(self) -> I_Ping:
        """return a copy using the c++ default copy constructor"""

    @overload
    def __copy__(self) -> I_Ping: ...

    @overload
    def __copy__(self) -> I_Ping: ...

    @overload
    def __deepcopy__(self, arg: dict, /) -> I_Ping: ...

    @overload
    def __deepcopy__(self, arg: dict, /) -> I_Ping: ...

    @overload
    def __str__(self) -> str: ...

    @overload
    def __str__(self) -> str:
        """Return object information as string"""

    @overload
    def __repr__(self) -> str: ...

    @overload
    def __repr__(self) -> str:
        """Return object information as string"""

    @overload
    def info_string(self, float_precision: int = 3, superscript_exponents: bool = True) -> str: ...

    @overload
    def info_string(self, float_precision: int = 3, superscript_exponents: bool = True) -> str:
        """Return object information as string"""

    @overload
    def print(self, float_precision: int = 3, superscript_exponents: bool = True) -> None: ...

    @overload
    def print(self, float_precision: int = 3, superscript_exponents: bool = True) -> None:
        """Print object information"""

    def has_timestamp(self) -> bool: ...

    def get_timestamp(self) -> float: ...

    def set_timestamp(self, timestamp: float) -> None: ...

    def has_datetime(self) -> bool:
        """
        Return true if the timestamp is available that can be converted to a datetime
        """

    def get_datetime(self, timezone_offset_hours: float = 0.0) -> object:
        """Return the timestamp as datetime object"""

    def set_datetime(self, datetime: object) -> None:
        """Set the timestamp using a datetime object"""

    def has_channel_id(self) -> bool: ...

    def get_channel_id(self) -> str: ...

    def set_channel_id(self, channel_id: str) -> None: ...

    def has_sensor_configuration(self) -> bool: ...

    def has_navigation_interpolator_latlon(self) -> bool: ...

    def has_sensor_data_latlon(self) -> bool: ...

    def get_sensor_configuration(self) -> themachinethatgoesping.navigation_nanopy.SensorConfiguration: ...

    def get_sensor_configuration_base_hash(self) -> int:
        """
        Returns the hash of the base sensor configuraiton.

        This hash can be used to get the correct navigation interpolator from
        the navigation_data_interface Note: This function is for testing and
        finding errors. It is rather slow.

        Returns:
            uint64_t
        """

    def set_sensor_configuration(self, sensor_configuration: themachinethatgoesping.navigation_nanopy.SensorConfiguration) -> None: ...

    def get_navigation_interpolator_latlon(self) -> themachinethatgoesping.navigation_nanopy.NavigationInterpolatorLatLon: ...

    def set_navigation_interpolator_latlon(self, nav_interpolator: themachinethatgoesping.navigation_nanopy.NavigationInterpolatorLatLon) -> None: ...

    def get_sensor_data_latlon(self) -> themachinethatgoesping.navigation_nanopy.datastructures.SensordataLatLon: ...

    def has_geolocation(self) -> bool: ...

    def get_geolocation(self, target_id: str | None = None) -> themachinethatgoesping.navigation_nanopy.datastructures.GeolocationLatLon: ...

    @property
    def bottom(self) -> I_PingBottom: ...

    @property
    def watercolumn(self) -> I_PingWatercolumn: ...

    def has_bottom(self) -> bool: ...

    def has_watercolumn(self) -> bool: ...
