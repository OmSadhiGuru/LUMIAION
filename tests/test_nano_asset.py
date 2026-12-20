import unittest
from unittest.mock import patch

from crypto_buy_timing import analyzer


class NanoAssetTest(unittest.TestCase):
    def test_nano_is_listed_with_kraken_pair(self):
        nano = [asset for asset in analyzer.ASSETS if asset["id"] == "nano"]
        self.assertEqual(len(nano), 1)
        self.assertEqual(nano[0]["name"], "Nano")
        self.assertIn("XNO", nano[0]["label"])
        self.assertEqual(nano[0]["kraken_pair"], "NANOUSD")

    def test_analyze_asset_returns_nano_entry(self):
        ohlc = [
            {
                "time": 1700000000 + i * 3600,
                "open": 1.0 + i * 0.01,
                "high": 1.0 + i * 0.01,
                "low": 1.0 + i * 0.01,
                "close": 1.0 + i * 0.01,
                "volume": 100.0,
            }
            for i in range(60)
        ]
        nano = next(asset for asset in analyzer.ASSETS if asset["id"] == "nano")
        with patch.object(analyzer, "fetch_ohlc", return_value=ohlc) as fetch:
            result = analyzer.analyze_asset(nano)
        fetch.assert_called_once_with("NANOUSD")
        self.assertEqual(result["id"], "nano")
        self.assertEqual(result["name"], "Nano")
        self.assertIn("XNO", result["label"])
        self.assertEqual(result["price"], ohlc[-1]["close"])
        self.assertIn("signal", result)
        self.assertIn("best_hours_utc", result)


if __name__ == "__main__":
    unittest.main()
