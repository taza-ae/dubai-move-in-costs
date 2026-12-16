# Monthly check

Once a month, and whenever someone reports a change:

1. `python3 tools/check_sources.py`. It fetches every source that allows scripts and looks for the phrases in
   `records/sources.json`. `CHANGED` means a phrase is gone: open the page and read the figure again.
2. DEWA's pages refuse scripts. Open these two in a browser and look for the phrases the script prints after `MANUAL`:
   - https://www.dewa.gov.ae/en/about-us/service-guide/consumer-services/move-in (tab "Service Fees")
   - https://www.dewa.gov.ae/en/about-us/service-guide/consumer-services/move-out (tab "Service Fees")
3. If a figure changed: close the old record with `effective_to`, add a new record with the new value and
   `effective_from`, update `checked` and the `check` phrases, run `python3 tools/build.py`,
   `python3 tools/make_vectors.py` and `python3 tools/make_figures.py`, add a line to `CHANGELOG.md`, and publish a
   new release.
4. Try to save a new Internet Archive copy of each source with `archive: null` and keep it only if it shows the same
   figures.
