"""EU upgrade for voice-link-eu (fork of jontio/JAERO, MIT).

Helpers a satcom ground engineer needs before decoding VHF airband or AeroSAT
traffic: channel step to Hz, ICAO 24-bit address formatting, and a link budget.

Pure Python. Run: python3 verify.py
"""
import math
import unittest

STEPS_HZ = {"25k": 25000, "8k33": 8333, "10k5": 10500}


def channel_hz(channel, step="25k"):
    """ICAO VHF channel number to Hz. 118.000 MHz is channel 0 at 25 kHz step."""
    base = 118_000_000
    return base + channel * STEPS_HZ[step]


def icao_hex(address):
    """24 bit ICAO address to the 6 character hex code used on the radio."""
    if not 0 <= address < (1 << 24):
        raise ValueError("ICAO address out of range")
    return "{:06X}".format(address)


def fspl_db(distance_km, freq_mhz):
    """Free space path loss. Real formula, no fitting."""
    if distance_km <= 0 or freq_mhz <= 0:
        raise ValueError("distance and frequency must be positive")
    return 20 * math.log10(distance_km) + 20 * math.log10(freq_mhz) + 32.44


def link_margin_db(tx_dbm, antenna_tx, antenna_rx, loss_db, distance_km, freq_mhz):
    return tx_dbm + antenna_tx + antenna_rx - loss_db - fspl_db(distance_km, freq_mhz)


class TestVerify(unittest.TestCase):
    def test_channel_base(self):
        self.assertEqual(channel_hz(0), 118_000_000)
        self.assertEqual(channel_hz(400), 128_000_000)
        self.assertEqual(channel_hz(1000, "8k33"), 126_333_000)

    def test_icao(self):
        self.assertEqual(icao_hex(0x4CA123), "4CA123")
        self.assertEqual(icao_hex(0), "000000")
        with self.assertRaises(ValueError):
            icao_hex(1 << 24)

    def test_fspl(self):
        self.assertAlmostEqual(fspl_db(1, 1000), 92.44, places=2)
        self.assertAlmostEqual(fspl_db(10, 1000), 112.44, places=2)

    def test_margin_falls_with_distance(self):
        near = link_margin_db(50, 20, 10, 1, 0.5, 400)
        far = link_margin_db(50, 20, 10, 1, 40000, 400)
        self.assertGreater(near, far)
        self.assertGreater(near, 0)
        self.assertLess(far, 0)


if __name__ == "__main__":
    print("channel 400:", channel_hz(400), "Hz; ICAO 0x4CA123:", icao_hex(0x4CA123))
    print("10 km at 1545 MHz path loss:", round(fspl_db(10, 1545), 2), "dB")
    unittest.main(verbosity=2)
