from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
    cast,
)

from attrs import define as _attrs_define

from ..models.get_v1_goals_get_todays_plan_response_200_when_user_has_a_goal_mushaf_id import (
    GetV1GoalsGetTodaysPlanResponse200WhenUserHasAGoalMushafId,
)
from ..models.get_v1_goals_get_todays_plan_response_200_when_user_has_a_goal_type import (
    GetV1GoalsGetTodaysPlanResponse200WhenUserHasAGoalType,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="GetV1GoalsGetTodaysPlanResponse200WhenUserHasAGoal")


@_attrs_define
class GetV1GoalsGetTodaysPlanResponse200WhenUserHasAGoal:
    """The Mushaf used to read on that day (will be included only when the type is QURAN)

    The id of the Mushaf being used.

    1 = QCFV2

      2 = QCFV1

      3 = Indopak

      4 = UthmaniHafs

      5 = KFGQPCHAFS

      6 = Indopak15Lines

      7 = Indopak16Lines

      11 = Tajweeed

      19 = QCFTajweedV4

        Attributes:
            id (str): The id of the activity day. Example: cmeswvdxx0004d294hpjdc7un.
            date (str): The date of the activity day. Example: 2023-09-31.
            progress (float): The progress of the reading goal of that activity day (if the user has a reading goal on that
                day). Example: 0.695.
            type_ (GetV1GoalsGetTodaysPlanResponse200WhenUserHasAGoalType): The type of the activity day Example: QURAN.
            mushaf_id (GetV1GoalsGetTodaysPlanResponse200WhenUserHasAGoalMushafId): The id of the Mushaf being used.

                1 = QCFV2

                  2 = QCFV1

                  3 = Indopak

                  4 = UthmaniHafs

                  5 = KFGQPCHAFS

                  6 = Indopak15Lines

                  7 = Indopak16Lines

                  11 = Tajweeed

                  19 = QCFTajweedV4 Example: 4.
            ranges (Union[Unset, list[str]]): The ranges read on that day (will be included only when the type is QURAN)
                Example: ['1:1-1:2'].
            pages_read (Union[Unset, float]): The number of pages read on that day (will be included only when the type is
                QURAN) Example: 1.637041020126048.
            seconds_read (Union[Unset, int]): The number of seconds spent reading on that day (will be included only when
                the type is QURAN) Example: 417.
            verses_read (Union[Unset, int]): The number of Ayahs read on that day (will be included only when the type is
                QURAN) Example: 24.
            manually_added_seconds (Union[Unset, int]): The number of seconds spent reading that was manually input by the
                user and not auto-tracked (will be included only when the type is QURAN) Example: 24.
            daily_target_pages (Union[Unset, float]): The number of pages user should read on that day to meet their goal's
                target if a goal was set (will be included only when the type is QURAN) Example: 1.637041020126048.
            daily_target_seconds (Union[Unset, int]): The number of seconds user should read on that day to meet their
                goal's target if a goal was set (will be included only when the type is QURAN) Example: 5.
            daily_target_ranges (Union[Unset, list[str]]): The range of Ayahs user should read on that day to meet their
                goal's target if a goal was set (will be included only when the type is QURAN) Example: ['1:1-1:2'].
            remaining_daily_target_ranges (Union[Unset, list[str]]): The remaining range of Ayahs user should read on that
                day to meet their goal's target if a goal was set (will be included only when the type is QURAN) Example:
                ['1:1-1:2'].
    """

    id: str
    date: str
    progress: float
    type_: GetV1GoalsGetTodaysPlanResponse200WhenUserHasAGoalType
    mushaf_id: GetV1GoalsGetTodaysPlanResponse200WhenUserHasAGoalMushafId
    ranges: Union[Unset, list[str]] = UNSET
    pages_read: Union[Unset, float] = UNSET
    seconds_read: Union[Unset, int] = UNSET
    verses_read: Union[Unset, int] = UNSET
    manually_added_seconds: Union[Unset, int] = UNSET
    daily_target_pages: Union[Unset, float] = UNSET
    daily_target_seconds: Union[Unset, int] = UNSET
    daily_target_ranges: Union[Unset, list[str]] = UNSET
    remaining_daily_target_ranges: Union[Unset, list[str]] = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        date = self.date

        progress = self.progress

        type_ = self.type_.value

        mushaf_id = self.mushaf_id.value

        ranges: Union[Unset, list[str]]
        if isinstance(self.ranges, Unset):
            ranges = UNSET
        else:
            ranges = self.ranges

        pages_read: Union[Unset, float]
        if isinstance(self.pages_read, Unset):
            pages_read = UNSET
        else:
            pages_read = self.pages_read

        seconds_read: Union[Unset, int]
        if isinstance(self.seconds_read, Unset):
            seconds_read = UNSET
        else:
            seconds_read = self.seconds_read

        verses_read: Union[Unset, int]
        if isinstance(self.verses_read, Unset):
            verses_read = UNSET
        else:
            verses_read = self.verses_read

        manually_added_seconds: Union[Unset, int]
        if isinstance(self.manually_added_seconds, Unset):
            manually_added_seconds = UNSET
        else:
            manually_added_seconds = self.manually_added_seconds

        daily_target_pages: Union[Unset, float]
        if isinstance(self.daily_target_pages, Unset):
            daily_target_pages = UNSET
        else:
            daily_target_pages = self.daily_target_pages

        daily_target_seconds: Union[Unset, int]
        if isinstance(self.daily_target_seconds, Unset):
            daily_target_seconds = UNSET
        else:
            daily_target_seconds = self.daily_target_seconds

        daily_target_ranges: Union[Unset, list[str]]
        if isinstance(self.daily_target_ranges, Unset):
            daily_target_ranges = UNSET
        else:
            daily_target_ranges = self.daily_target_ranges

        remaining_daily_target_ranges: Union[Unset, list[str]]
        if isinstance(self.remaining_daily_target_ranges, Unset):
            remaining_daily_target_ranges = UNSET
        else:
            remaining_daily_target_ranges = self.remaining_daily_target_ranges

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "date": date,
                "progress": progress,
                "type": type_,
                "mushafId": mushaf_id,
            }
        )
        if ranges is not UNSET:
            field_dict["ranges"] = ranges
        if pages_read is not UNSET:
            field_dict["pagesRead"] = pages_read
        if seconds_read is not UNSET:
            field_dict["secondsRead"] = seconds_read
        if verses_read is not UNSET:
            field_dict["versesRead"] = verses_read
        if manually_added_seconds is not UNSET:
            field_dict["manuallyAddedSeconds"] = manually_added_seconds
        if daily_target_pages is not UNSET:
            field_dict["dailyTargetPages"] = daily_target_pages
        if daily_target_seconds is not UNSET:
            field_dict["dailyTargetSeconds"] = daily_target_seconds
        if daily_target_ranges is not UNSET:
            field_dict["dailyTargetRanges"] = daily_target_ranges
        if remaining_daily_target_ranges is not UNSET:
            field_dict["remainingDailyTargetRanges"] = remaining_daily_target_ranges

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        date = d.pop("date")

        progress = d.pop("progress")

        type_ = GetV1GoalsGetTodaysPlanResponse200WhenUserHasAGoalType(d.pop("type"))

        mushaf_id = GetV1GoalsGetTodaysPlanResponse200WhenUserHasAGoalMushafId(
            d.pop("mushafId")
        )

        def _parse_ranges(data: object) -> Union[Unset, list[str]]:
            if isinstance(data, Unset):
                return data
            if not isinstance(data, list):
                raise TypeError()
            ranges_type_0 = cast(list[str], data)

            return ranges_type_0

        ranges = _parse_ranges(d.pop("ranges", UNSET))

        def _parse_pages_read(data: object) -> Union[Unset, float]:
            if isinstance(data, Unset):
                return data
            return cast(Union[Unset, float], data)

        pages_read = _parse_pages_read(d.pop("pagesRead", UNSET))

        def _parse_seconds_read(data: object) -> Union[Unset, int]:
            if isinstance(data, Unset):
                return data
            return cast(Union[Unset, int], data)

        seconds_read = _parse_seconds_read(d.pop("secondsRead", UNSET))

        def _parse_verses_read(data: object) -> Union[Unset, int]:
            if isinstance(data, Unset):
                return data
            return cast(Union[Unset, int], data)

        verses_read = _parse_verses_read(d.pop("versesRead", UNSET))

        def _parse_manually_added_seconds(data: object) -> Union[Unset, int]:
            if isinstance(data, Unset):
                return data
            return cast(Union[Unset, int], data)

        manually_added_seconds = _parse_manually_added_seconds(
            d.pop("manuallyAddedSeconds", UNSET)
        )

        def _parse_daily_target_pages(data: object) -> Union[Unset, float]:
            if isinstance(data, Unset):
                return data
            return cast(Union[Unset, float], data)

        daily_target_pages = _parse_daily_target_pages(d.pop("dailyTargetPages", UNSET))

        def _parse_daily_target_seconds(data: object) -> Union[Unset, int]:
            if isinstance(data, Unset):
                return data
            return cast(Union[Unset, int], data)

        daily_target_seconds = _parse_daily_target_seconds(
            d.pop("dailyTargetSeconds", UNSET)
        )

        def _parse_daily_target_ranges(data: object) -> Union[Unset, list[str]]:
            if isinstance(data, Unset):
                return data
            if not isinstance(data, list):
                raise TypeError()
            daily_target_ranges_type_0 = cast(list[str], data)

            return daily_target_ranges_type_0

        daily_target_ranges = _parse_daily_target_ranges(
            d.pop("dailyTargetRanges", UNSET)
        )

        def _parse_remaining_daily_target_ranges(
            data: object,
        ) -> Union[Unset, list[str]]:
            if isinstance(data, Unset):
                return data
            if not isinstance(data, list):
                raise TypeError()
            remaining_daily_target_ranges_type_0 = cast(list[str], data)

            return remaining_daily_target_ranges_type_0

        remaining_daily_target_ranges = _parse_remaining_daily_target_ranges(
            d.pop("remainingDailyTargetRanges", UNSET)
        )

        get_v1_goals_get_todays_plan_response_200_when_user_has_a_goal = cls(
            id=id,
            date=date,
            progress=progress,
            type_=type_,
            mushaf_id=mushaf_id,
            ranges=ranges,
            pages_read=pages_read,
            seconds_read=seconds_read,
            verses_read=verses_read,
            manually_added_seconds=manually_added_seconds,
            daily_target_pages=daily_target_pages,
            daily_target_seconds=daily_target_seconds,
            daily_target_ranges=daily_target_ranges,
            remaining_daily_target_ranges=remaining_daily_target_ranges,
        )

        return get_v1_goals_get_todays_plan_response_200_when_user_has_a_goal
