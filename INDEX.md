# Index
| Case | Claim | Log |
|---|---|---|
| receive_listed | receive currencies | logs/run.log:2 |
| send_listed | send currencies | logs/run.log:3 |
| xrp_excluded | XRP excluded | logs/run.log:4 |
| duplicates_removed | dedup | logs/run.log:5 |
| ledger_pinned | ledger index | logs/run.log:6 |
| empty_lists | empty valid | logs/run.log:7 |
ALL_CHECKS_PASSED logs/run.log:8 Rerun python3 check_currencies.py; sha256sum -c MANIFEST.sha256
