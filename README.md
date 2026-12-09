# Hashpower Price Index

What does it cost to rent hashrate today? This tiny, dependency-free CLI prints the
[RentHash Hashpower Price Index](https://renthash.io/hashpower-price-index): the median
price to rent **1 unit of hashrate for 24 hours**, per mining algorithm (SHA-256, Scrypt,
RandomX, KawPow, Etchash, Equihash, X11, NeoScrypt, Lyra2REv3), calculated from live
in-stock packages and refreshed every 10 minutes.

```
$ python3 hashpower_index.py
Algorithm   Unit        Median        Low       High  Packages
SHA-256     TH/s       $0.2013    $0.0655    $0.3304        46
...
```

## Usage

```bash
python3 hashpower_index.py                 # table for every algorithm
python3 hashpower_index.py --algo sha256   # one algorithm
python3 hashpower_index.py --json          # raw data
```

Python 3.8+, standard library only.

## Use the data directly

- JSON feed: https://renthash.io/hashpower-price-index.json (CORS enabled)
- Embeddable widget and methodology: https://renthash.io/hashpower-price-index

Field reference (per algorithm): `median_usd_per_unit_day`, `low_usd_per_unit_day`,
`high_usd_per_unit_day`, `unit`, `packages_in_stock`, `packages_sampled`.

## License

Code: MIT. Data: free to use with a link to
[the Hashpower Price Index](https://renthash.io/hashpower-price-index).
