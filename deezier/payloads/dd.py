from dataclasses import dataclass

from deezier.enums.dd import DolbyDigitalChannels
from deezier.enums.shared import LoudnessPreset
from deezier.payloads.shared import StereoMixPayload


@dataclass(slots=True)
class DDPayload(StereoMixPayload):
    channels: DolbyDigitalChannels
    # split DEE encoders only: loudness correction target (None = measure only)
    loudness_target: int | None = None
    peak_limit: float | None = None
    loudness_preset: LoudnessPreset = LoudnessPreset.MANUAL
