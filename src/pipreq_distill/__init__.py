"""pipreq-distill: Resolve pip dependency conflicts by intelligently removing problematic packages."""

from pipreq_distill.models import PackageInfo, ResolvedResult

try:
    from pipreq_distill.__version__ import __version__
except ImportError:  # not built yet
    __version__ = "0.0.0+unknown"
__all__ = ["PackageInfo", "ResolvedResult", "__version__"]
