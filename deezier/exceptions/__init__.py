class DeeZierError(Exception):
    """Base DeeZier error"""


class NotEnoughSpaceError(DeeZierError):
    """Custom error class to for insufficient storage"""


class PathTooLongError(DeeZierError):
    """Custom error class to for path names that are too long"""


class InvalidExtensionError(DeeZierError):
    """Custom error class for invalid file extensions"""


class ChannelMixError(DeeZierError):
    """Custom error class for invalid channel mix configurations"""


class AutoChannelDetectionError(DeeZierError):
    """Custom error class for failure to automatically calculate output channels"""


class InputFileNotFoundError(DeeZierError):
    """Custom error class for missing input files"""


class OutputFileNotFoundError(DeeZierError):
    """Custom error class for missing input files"""


class MediaInfoError(DeeZierError):
    """Custom class for MediaInfo errors"""


class DependencyNotFoundError(DeeZierError):
    """Custom exception class to call when a dependency is not found"""


class InvalidDelayError(DeeZierError):
    """Class to raise in the event of an invalid delay input"""


class OutputExistsError(DeeZierError):
    """Raised when the intended output file already exists and overwrite was not enabled."""


class UnsupportedDeeFeatureError(DeeZierError):
    """Raised when the installed DEE cannot honour a requested option."""


class InvalidAtmosInputError(DeeZierError):
    """Raised when input file is an incompatible Atmos input."""
