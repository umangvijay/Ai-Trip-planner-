import unittest

from festival_data import (
    get_festivals_by_month,
    get_festivals_by_country,
    get_budget_friendly_festivals,
)


class FestivalCatalogTests(unittest.TestCase):
    def test_march_lookup_is_case_independent(self):
        march = get_festivals_by_month("March")
        self.assertEqual(march, get_festivals_by_month("MARCH"))
        self.assertTrue(any(row["country"] == "India" for row in march))
        self.assertEqual(get_festivals_by_month("unknown"), [])

    def test_country_and_budget_filters(self):
        japan = get_festivals_by_country("japan")
        self.assertTrue(japan)
        self.assertTrue(all(row["country"] == "Japan" for row in japan))
        affordable = get_budget_friendly_festivals()
        self.assertTrue(affordable)
        self.assertTrue(all(row["budget_range"] == "budget-friendly" for row in affordable))
