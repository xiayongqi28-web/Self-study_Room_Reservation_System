import unittest
from datetime import datetime

from fastapi import HTTPException

from m1_demo.app import interval


class ReservationIntervalTests(unittest.TestCase):
    def test_normalizes_beijing_times_to_seconds(self):
        start, end, parsed_start, parsed_end = interval('2026-10-21T09:00', '2026-10-21T11:00')

        self.assertEqual(start, '2026-10-21T09:00:00')
        self.assertEqual(end, '2026-10-21T11:00:00')
        self.assertEqual(parsed_start, datetime(2026, 10, 21, 9))
        self.assertEqual(parsed_end, datetime(2026, 10, 21, 11))

    def test_rejects_invalid_dates(self):
        for start, end in (
            ('2026-02-30T09:00', '2026-03-01T11:00'),
            ('2026-10-21T09:00', 'invalid'),
        ):
            with self.subTest(start=start, end=end):
                with self.assertRaises(HTTPException) as error:
                    interval(start, end)
                self.assertEqual(error.exception.status_code, 422)
                self.assertEqual(error.exception.detail, '时间格式错误')

    def test_rejects_time_zone_suffix_on_either_endpoint(self):
        for start, end in (
            ('2026-10-21T09:00+08:00', '2026-10-21T11:00'),
            ('2026-10-21T09:00', '2026-10-21T11:00Z'),
        ):
            with self.subTest(start=start, end=end):
                with self.assertRaises(HTTPException) as error:
                    interval(start, end)
                self.assertEqual(error.exception.status_code, 422)
                self.assertEqual(error.exception.detail, '请使用北京时间，不携带时区后缀')

    def test_end_must_follow_start(self):
        for end in ('2026-10-21T09:00', '2026-10-21T08:00'):
            with self.subTest(end=end):
                with self.assertRaises(HTTPException) as error:
                    interval('2026-10-21T09:00', end)
                self.assertEqual(error.exception.status_code, 422)
                self.assertEqual(error.exception.detail, '结束时间必须晚于开始时间')
