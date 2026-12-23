# voice-link-eu

EU rebrand of [jontio/JAERO](https://github.com/jontio/JAERO), forked 2026-12-23.

## Licence

JAERO is MIT. The copyright notice and the permission notice are kept in
`LICENSE`. MIT allows a rebrand with the notice kept.

## What this fork adds

`eu/verify.py` holds checks a satcom ground engineer needs: VHF channel number
to Hz at 25 kHz and 8.33 kHz steps, ICAO 24-bit address to hex, free space path
loss, and a link margin.

```bash
python3 eu/verify.py
```

Result on 2026-12-23: 4 tests, all pass.

## Upstream

All credit for the decoder goes to Jonathan Olds and the JAERO contributors.
