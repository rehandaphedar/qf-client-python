from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define

from ..models.post_v1_activity_days_quran_mushaf_id import (
    PostV1ActivityDaysQURANMushafId,
)

T = TypeVar("T", bound="PostV1ActivityDaysQURAN")


@_attrs_define
class PostV1ActivityDaysQURAN:
    """
    Attributes:
        seconds (int): Seconds spent reading the current request's ranges Example: 5.
        ranges (list[str]): Current request's read range of Ayahs Example: ['1:5-1:10'].
        mushaf_id (PostV1ActivityDaysQURANMushafId): The id of the Mushaf being used.

            1 = QCFV2

              2 = QCFV1

              3 = Indopak

              4 = UthmaniHafs

              5 = KFGQPCHAFS

              6 = Indopak15Lines

              7 = Indopak16Lines

              11 = Tajweeed

              19 = QCFTajweedV4 Example: 4.
    """

    seconds: int
    ranges: list[str]
    mushaf_id: PostV1ActivityDaysQURANMushafId

    def to_dict(self) -> dict[str, Any]:
        seconds = self.seconds

        ranges = self.ranges

        mushaf_id = self.mushaf_id.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "seconds": seconds,
                "ranges": ranges,
                "mushafId": mushaf_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        seconds = d.pop("seconds")

        ranges = cast(list[str], d.pop("ranges"))

        mushaf_id = PostV1ActivityDaysQURANMushafId(d.pop("mushafId"))

        post_v1_activity_days_quran = cls(
            seconds=seconds,
            ranges=ranges,
            mushaf_id=mushaf_id,
        )

        return post_v1_activity_days_quran
