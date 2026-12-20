from pathlib import Path
import pandas as pd
raw = pd.read_csv('job-board-applications.csv', parse_dates=['applied_on'])
d = raw.drop_duplicates().copy()
assert d.application_id.is_unique and d.application_id.notna().all()
mode = d.work_mode.str.lower().str.replace('-', '_')
print('Rows, exact duplicates, corrected modes, missing sources:',len(raw),len(raw)-len(d),(mode!=d.work_mode).sum(),d.source.isna().sum())
d['work_mode'] = mode
d['source'] = d.source.fillna('Unknown')
for col in ['hired','interviewed','shortlisted']:
    assert d[col].isin(['yes','no']).all()
    d[col] = d[col].eq('yes')
assert d.steps_done.isin(range(5)).all() and d.stipend_inr_month.ge(0).all()
assert d.days_to_first_reply.dropna().ge(0).all()
print('Funnel reversals, shortlisted with blank reply:', ((d.hired & ~d.interviewed)|(d.interviewed & ~d.shortlisted)).sum(),(d.shortlisted & d.days_to_first_reply.isna()).sum())
# %%
def rates(keys, outcome):
    t = d.groupby(keys)[outcome].agg(['sum','size'])
    t['per100'] = 100*t['sum']/t['size']
    return t
overall = rates('source','hired').sort_values('per100',ascending=False)
roles = rates(['role_category','source'],'hired')
print(overall.round(2),roles.round(2),sep='\n')
# %%
d['completion'] = d.steps_done.eq(4).map({True:'All 4',False:'0–3'})
short = rates('completion','shortlisted')
print(short.round(2), rates('steps_done','shortlisted').round(2),sep='\n')
print('Difference in percentage points:',round(short.per100['All 4']-short.per100['0–3'],2))
# %%
d['pay'] = d.stipend_inr_month.gt(0).map({True:'Paid',False:'Unpaid'})
def replies(frame):
    t = frame.groupby('pay').days_to_first_reply.agg(['size','count','median','mean'])
    t['pending'] = t['size']-t['count']
    t['pending_pct'] = 100*t.pending/t['size']
    return t
reply = replies(d)
print(reply.round(2), 'July and August only',replies(d[d.applied_on.dt.month<9]).round(2),sep='\n')
print('Unpaid minus paid, percentage points:',round(reply.pending_pct['Unpaid']-reply.pending_pct['Paid'],2))
# %%
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
cols = overall.drop(index='Unknown').index
rows = ['Overall'] + sorted(d.role_category.unique())
fig,ax = plt.subplots(figsize=(11,6.6))
ax.set(xlim=(-1.45,5),ylim=(7,0))
ax.axis('off')
fig.subplots_adjust(left=.04,right=.97,top=.76,bottom=.16)
fig.text(.045,.91,'Referrals lead overall, but only in Design and Marketing',fontsize=19,weight='bold',color='#132d44')
fig.text(.045,.85,'Hires per 100 applications   /   July–September 2026                         Teal marks the highest rate in each row.',fontsize=11)
for j,c in enumerate(cols):
    ax.text(j+.5,-.18,c.title(),ha='center',weight='bold')
for i,r in enumerate(rows):
    t = (overall if i==0 else roles.loc[r]).loc[cols]
    ax.text(-1.42,i+.5,r,va='center',fontsize=12,weight='bold',color='#132d44')
    for j,c in enumerate(cols):
        v = t.loc[c]
        best = v.per100==t.per100.max()
        ink = 'white' if best else '#183750'
        ax.add_patch(Rectangle((j+.015,i+.02),.97,.96,color='#007568' if best else '#dce8f2' if i==0 else '#eef4f8'))
        ax.text(j+.5,i+.36,f'{v.per100:.1f}',ha='center',va='center',color=ink,weight='bold',fontsize=13)
        ax.text(j+.5,i+.73,f"{int(v['sum'])} / {int(v['size'])}",ha='center',va='center',color=ink,fontsize=9)
fig.text(.045,.09,'Small figures show hires / applications. The 15 applications without a source produced no hires and are omitted.',fontsize=10)
fig.text(.045,.05,'Read small groups cautiously. Finance had just one hire across all sources.',fontsize=10)
plt.savefig('Source-rates.png',dpi=180)
plt.show()
