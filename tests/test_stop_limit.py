import time
import unittest

import main


def trade(status="open", **kw):
    now = int(time.time() * 1000)
    return {"symbol": "BTCUSD", "status": status, "outcome_ts": now if status == "sl" else None, **kw}


class StopLimitTest(unittest.TestCase):
    def total(self, *trades):
        state = {"trade_journal": list(trades)}
        return main.stops_today(state, "BTCUSD") + main.open_risks(state, "BTCUSD")

    def test_open_trades_count(self):
        self.assertEqual(self.total(trade(), trade()), 2)
        self.assertEqual(self.total(trade("sl"), trade()), 2)

    def test_safe_or_silent_trades_do_not_count(self):
        self.assertEqual(self.total(trade(tp1_hit=True), trade(shadow=True), trade(symbol="XAUUSD")), 0)


if __name__ == "__main__":
    unittest.main()
