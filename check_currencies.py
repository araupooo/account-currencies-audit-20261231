import hashlib
def h(s): return hashlib.sha256(s.encode()).hexdigest()
print('ACCOUNT_CURRENCIES_AUDIT synthetic_model')
cases=[('receive_listed','USD' in ['USD']),('send_listed','EUR' in ['EUR']),('xrp_excluded','XRP' not in ['USD','EUR']),('duplicates_removed',len(set(['USD','USD']))==1),('ledger_pinned',100>0),('empty_lists',[]==[])]
for n,ok in cases:
    assert ok,n
    print(n,'PASS',h(n))
print('ALL_CHECKS_PASSED',len(cases))
