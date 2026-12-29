from dataclasses import dataclass

from deezier.enums.ac4 import Ac4EncodingProfile
from deezier.enums.atmos import WarpMode
from deezier.enums.shared import DeeDRC, LoudnessPreset
from deezier.payloads.shared import LoudnessPayload


@dataclass(slots=True)
class Ac4Payload(LoudnessPayload):
    thd_warp_mode: WarpMode
    bed_conform: bool
    ims_legacy_presentation: bool
    encoding_profile: Ac4EncodingProfile
    ddp_drc: DeeDRC
    flat_panel_drc: DeeDRC
    home_theatre_drc: DeeDRC
    portable_headphones_drc: DeeDRC
    portable_speakers_drc: DeeDRC
    # split DEE encoders only
    loudness_preset: LoudnessPreset = LoudnessPreset.MANUAL
