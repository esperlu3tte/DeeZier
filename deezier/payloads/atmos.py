from dataclasses import dataclass

from deezier.enums.atmos import AtmosMode, WarpMode
from deezier.enums.shared import LoudnessPreset
from deezier.payloads.shared import DownmixOnlyPayload


@dataclass(slots=True)
class AtmosPayload(DownmixOnlyPayload):
    atmos_mode: AtmosMode
    thd_warp_mode: WarpMode
    bed_conform: bool
    # split DEE encoders only
    loudness_preset: LoudnessPreset = LoudnessPreset.MANUAL
