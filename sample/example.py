"""
This is a module with sample Python classes, exceptions, functions, etc.
"""

import enum
import sys
import typing
from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Literal, NewType, Optional, ParamSpec, TypeVar, Union

from .auxiliary import int8, int16, uint32, uint64
from .enumeration import extend_enum

if sys.version_info >= (3, 11):
    from typing import LiteralString, Self
else:
    from typing_extensions import LiteralString, Self

JsonType = None | bool | int | float | str | dict[str, "JsonType"] | list["JsonType"]

SimpleType = bool | int | float | str

MyNewType = NewType("MyNewType", str)

P = ParamSpec("P")
R = TypeVar("R")


@enum.unique
class EnumType(enum.Enum):
    """
    This is an enumeration with unique values.
    """

    enabled = "enabled"
    "Documents the enumeration member `enabled`."

    disabled = "disabled"
    "Documents the enumeration member `disabled`."

    active = "active"
    inactive = "inactive"


@enum.unique
class BaseEnum(enum.Enum):
    """
    An enumeration type to be extended with additional enumeration values.
    """

    unspecified = "__unspecified__"


@enum.unique
@extend_enum(BaseEnum)
class ExtendedEnumType(enum.Enum):
    """
    An enumeration type that extends the value set of another.
    """

    on = "*`on`*"
    "Documents the enumeration member `on`."

    off = "*`off`*"
    "Documents the enumeration member `off`."


class MyException(Exception):
    """
    A custom exception type.
    """


class PlainClass:
    """
    A plain class.

    The factory function :meth:`create` returns a new instance of this class.

    :param timestamp: A member variable of type `datetime` (in UTC).
    """

    timestamp: datetime

    def __init__(self, timestamp: datetime) -> None:
        self.timestamp = timestamp

    @classmethod
    def create(cls) -> Self:
        """
        This factory function creates a new instance of this class.
        """

        return cls(datetime.now(tz=timezone.utc))

    def equals(self, other: Self) -> bool:
        """
        Checks whether the two instances are equal.
        """

        return self.timestamp == other.timestamp

    def to_json(self) -> "JsonType":
        """
        Serializes the data to JSON.

        :returns: A JSON object.
        """

        return {"timestamp": self.timestamp.isoformat()}

    @staticmethod
    def from_json(obj: "JsonType") -> "PlainClass":
        """
        De-serializes the data from JSON.

        :param obj: A JSON object.
        :returns: An instance of this class.
        """

        o = typing.cast(dict[str, JsonType], obj)
        return PlainClass(timestamp=datetime.fromisoformat(typing.cast(str, o["timestamp"])))


@dataclass
class SampleClass:
    """
    A data-class with several member variables.

    This class is extended by a :class:`derived class <DerivedClass>`.

    This class implements total ordering with :meth:`__lt__`, :meth:`SampleClass.__le__`, :meth:`SampleClass.__ge__` and :meth:`__gt__`.

    Serialization is provided by the function :meth:`to_json`, deserialization is achieved via the factory function :meth:`from_json`.

    Class doc-strings can include code blocks.

    A code block formatted as HTML:

    ```html
    <html>
        <body>
            <p>A paragraph.</p>
        </body>
    </html>
    ```

    A code block formatted as Python:

    ```python
    if sys.version_info > (3, 10):
        SimpleType = bool | int | float | str
    ```

    See also: https://www.iana.org/help/example-domains

    :param boolean: A member variable of type `bool`.
    :param integer: A member variable of type `int`.
    :param double: A member variable of type `float`.
    :param string: A member variable of type `str`.
    :param enumeration: A member variable with an enumeration type.
    :param value: A member variable of a compile-time distinct type defined with `NewType`.
    :param forward: A member variable with a forward reference to a compile-time distinct type.
    """

    boolean: bool
    integer: int
    double: float
    string: str
    enumeration: EnumType
    value: MyNewType
    forward: "MyNewType"

    def __lt__(self, other: "SampleClass") -> bool:
        """
        A custom implementation for *less than*.

        :param other: A reference to :class:`SampleClass`.
        """

        return self.integer < other.integer

    def __le__(self, other: "SampleClass") -> bool:
        "A custom implementation for *less than or equal*."

        return self.integer <= other.integer

    def __ge__(self, other: "SampleClass") -> bool:
        "A custom implementation for *greater than or equal*."

        return self.integer >= other.integer

    def __gt__(self, other: "SampleClass") -> bool:
        "A custom implementation for *greater than*."

        return self.integer > other.integer

    def to_json(self) -> "JsonType":
        """
        Serializes the data to JSON.

        :returns: A JSON object.
        """

        return {
            "boolean": self.boolean,
            "integer": self.integer,
            "double": self.double,
            "string": self.string,
            "enumeration": self.enumeration.value,
            "value": self.value,
            "forward": self.forward,
        }

    @staticmethod
    def from_json(obj: "JsonType") -> "SampleClass":
        """
        De-serializes the data from JSON.

        :param obj: A JSON object.
        :returns: An instance of this class.
        """

        o = typing.cast(dict[str, JsonType], obj)
        return SampleClass(
            boolean=typing.cast(bool, o["boolean"]),
            integer=typing.cast(int, o["integer"]),
            double=typing.cast(float, o["double"]),
            string=typing.cast(str, o["string"]),
            enumeration=EnumType(o["enumeration"]),
            value=MyNewType("value"),
            forward=MyNewType("forward"),
        )


@dataclass
class DerivedClass(SampleClass):
    """
    This data-class derives from another base class.

    :param union: A union of several types.
    :param json: A complex type with type substitution.
    """

    union: SimpleType
    json: JsonType


@dataclass
class FixedWidthIntegers:
    """
    Fixed-width integers have a compact representation.

    :param integer8: A signed integer of 8 bits.
    :param integer16: A signed integer of 16 bits.
    :param unsigned32: An unsigned integer of 32 bits.
    :param unsigned64: An unsigned integer of 64 bits.
    """

    integer8: int8
    integer16: int16
    unsigned32: uint32
    unsigned64: uint64


@dataclass
class LiteralValues:
    """
    A data-class with members whose value is one of the pre-defined constants.

    :param boolean: A member variable that assumes constants of type `bool`.
    :param integer: A member variable that assumes constants of type `int`.
    :param string: A member variable that assumes constants of type `float`.
    :param constant: A member variable that is a literal string.
    """

    boolean: Literal[True, False]
    integer: Literal[1, 2, 3]
    string: Literal["a", "b", "c"]
    constant: LiteralString


@dataclass
class OptionalValues:
    """
    A data-class with optional member variables.

    :param boolean: An optional member variable of type `bool`.
    :param integer: An optional member variable of type `int`.
    :param double: An optional member variable of type `float`.
    :param string: An optional member variable of type `str`.
    :param enumeration: An optional member variable with an enumeration type.
    :param complex: An optional member variable of a user-defined class.
    :param optional: A member variable with `typing.Optional`.
    :param union: A member variable with `typing.Union`.
    """

    boolean: bool | None
    integer: int | None
    double: float | None
    string: str | None
    enumeration: EnumType | None
    complex: SampleClass | None
    optional: Optional["SampleClass"]
    union: Union[SampleClass, "DerivedClass", None]


@dataclass
class LookupTable:
    """
    This table maps an integer key to a string value.

    :param id: Primary key.
    :param value: Lookup value.
    """

    id: int
    value: str


@dataclass
class EntityTable:
    """
    This class represents a table in a database or data warehouse.

    :param primary_key: Primary key of the table.
    :param updated_at: The time the record was created or last modified.
    :param foreign_key: A column with a foreign key to another table.
    :param string_ref: A foreign key written as a string-literal annotation (forward reference).
    :param unique_key: A column with unique values only.
    """

    primary_key: int
    updated_at: datetime
    foreign_key: LookupTable
    string_ref: "LookupTable"
    unique_key: str


class Skipped:
    """
    This class is not documented when the appropriate predicate is passed to the generator.

    Pass the following predicate to have this class ignored when generating documentation:
    ```
    lambda cls: getattr(cls, "ignore", None) is not True
    ```
    """

    ignore = True


def decorator(fn: Callable[P, R]) -> Callable[P, R]:
    "This is a decorator function."

    return fn


def send_message(
    sender: str,
    recipient: str,
    message_body: str,
    priority: int = 1,
) -> int:
    """
    Sends a message.

    This function is in the same module as :class:`SampleClass` and :class:`DerivedClass`.

    :param sender: The person sending the message.
    :param recipient: The recipient of the message.
    :param message_body: The body of the message.
    :param priority: The priority of the message, can be a number 1-5.
    :returns: The message identifier.
    """
    return 23


Payload = NewType("Payload", PlainClass)


async def listen() -> None:
    """
    Listens for incoming connections.

    This function references several other entities:

    * the function :func:`send_message`
    * the class :class:`PlainClass`
    * the new type :class:`Payload`
    * the decorator :deco:`decorator`
    * the exception :exc:`MyException`
    """


if __name__ == "__main__":
    from pathlib import Path

    from markdown_doc.generator import MarkdownAnchorStyle, MarkdownGenerator, MarkdownOptions, PartitionStrategy

    MarkdownGenerator(
        [sys.modules[__name__]],
        options=MarkdownOptions(
            anchor_style=MarkdownAnchorStyle.GITBOOK,
            partition_strategy=PartitionStrategy.SINGLE,
            include_private=False,
            stdlib_links=True,
        ),
        predicate=lambda cls: getattr(cls, "ignore", None) is not True,
    ).generate(Path(__file__).parent.parent / "docs")
