"""Tests for the timing presets."""

import unittest

from pywinauto.timings import TimeConfig


class FastTimingsTest(unittest.TestCase):

    def test_cpu_usage_wait_timeout_is_capped_once(self):
        timings = TimeConfig()
        timings.defaults()
        timings.fast()
        self.assertEqual(timings.cpu_usage_wait_timeout, 1)
        timings.fast()
        self.assertEqual(timings.cpu_usage_wait_timeout, 1)

    def test_short_cpu_usage_wait_timeout_is_preserved(self):
        timings = TimeConfig()
        timings.defaults()
        timings.cpu_usage_wait_timeout = 0.3
        timings.fast()
        self.assertEqual(timings.cpu_usage_wait_timeout, 0.3)
