from collections.abc import Callable, Collection, Mapping, Sequence
from typing import Any, IO, Self, TypeVar

T = TypeVar("T")

class YAMLWizard:
    def __init_subclass__(
        cls,
        *,
        key_transform: Any = ...,
        **kwargs: Any,
    ) -> None: ...
    def to_yaml(
        self,
        *,
        encoder: Callable[..., Any] | None = ...,
        **encoder_kwargs: Any,
    ) -> str: ...
    @classmethod
    def from_yaml(
        cls: type[Self],
        string_or_stream: str | IO[str],
        *,
        decoder: Callable[..., Any] | None = ...,
        **decoder_kwargs: Any,
    ) -> Self: ...

def fromdict(cls: type[T], d: dict[str, Any]) -> T: ...
def asdict(
    o: object,
    *,
    cls: type[Any] | None = ...,
    dict_factory: Callable[..., Any] = ...,
    exclude: Collection[str] | None = ...,
    **kwargs: Any,
) -> dict[str, Any]: ...
def json_field(
    keys: str | Sequence[str],
    *,
    all: bool = ...,
    dump: bool = ...,
    default: Any = ...,
    default_factory: Callable[[], Any] = ...,
    init: bool = ...,
    repr: bool = ...,
    hash: bool | None = ...,
    compare: bool = ...,
    metadata: Mapping[str, Any] | None = ...,
) -> Any: ...
