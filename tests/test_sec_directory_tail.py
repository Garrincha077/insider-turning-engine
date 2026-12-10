from datetime import date

from insider_turning_engine.pipeline.sec_acquisition import directory_tail_status


def test_directory_tail_separates_acquired_rows_from_unlisted_weekdays():
    days = tuple(date(2026, 12, day) for day in (2, 3, 4))
    assert directory_tail_status(days, start=days[0], end=date(2026, 12, 8)) == {
        "latestListedMasterDay": "2026-12-04",
        "unlistedTrailingWeekdays": ["2026-12-07", "2026-12-08"],
        "directoryTailStatus": "UNCONFIRMED",
    }


def test_directory_tail_does_not_count_weekends_or_prior_unlisted_dates():
    days = (date(2026, 12, 7), date(2026, 12, 11))
    assert directory_tail_status(days, start=days[0], end=date(2026, 12, 13)) == {
        "latestListedMasterDay": "2026-12-11",
        "unlistedTrailingWeekdays": [],
        "directoryTailStatus": "NO_UNLISTED_WEEKDAY_TAIL",
    }


def test_empty_holiday_listing_remains_unconfirmed_not_a_claim_of_missing_data():
    holiday = date(2026, 12, 25)
    assert directory_tail_status((), start=holiday, end=holiday) == {
        "latestListedMasterDay": None,
        "unlistedTrailingWeekdays": ["2026-12-25"],
        "directoryTailStatus": "UNCONFIRMED",
    }
