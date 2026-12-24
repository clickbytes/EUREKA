"""R268 F04: the count of list entries. Lists are copied by hand, not read from files."""
users = {'QNT': {'FR04', 'FR05', 'FR20', 'FR43'}, 'SPC': {'FR04', 'FR05', 'FR20', 'FR43'},
         'CNT': {'FR04', 'FR05', 'FR43'}, 'OSP': {'FR20'}}
covered = {'QNT': {'FR04', 'FR20', 'FR43'},  # FR05's floor; FR43's floor is the entry FLO
           'SPC': set(),                     # momentum events and wall idealisation open
           'CNT': {'FR04', 'FR05', 'FR43'},  # derived statement carries over
           'OSP': {'FR20'}}
removed = {p for p, u in users.items() if u <= covered[p]}
assert removed == {'CNT', 'OSP'}
assert users['QNT'] - covered['QNT'] == {'FR05'}
new = {'EGN', 'AEQ', 'OEN', 'IRR', 'SPV', 'JSS', 'MON'}
assert len(new) - len(removed) == 5
assert len(new) - len(removed | {'SPC'}) == 4
assert not (new & set(users))
assert len({'EGN', 'AEQ', 'IRR'}) >= len(removed | {'SPC'})   # even three new cannot lower the total
print('F04 ok')
