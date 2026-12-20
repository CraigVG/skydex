"""Draw the dated MPC comparison from mpc.json with matplotlib. No fit."""
import datetime as dt
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from rebuild import HERE, utc, verify

data = verify()
ink, muted = '#162f43', '#445c6c'
styles = [
    ('o', '#006d6b', 'Submitted and in MPC record'),
    ('D', '#7761ad', 'Other MPC observation'),
    ('X', '#ba4f20', 'Submitted and still isolated'),
]
fig = plt.figure(figsize=(11, 5.1), dpi=130, facecolor='white')
fig.text(.036, .904, 'Which observations appear under each designation?',
         fontsize=18, weight='bold', color=ink)
fig.text(.037, .839, 'MPC records on 20 December 2026    /    Marks group observations by year (left) or UTC day (right)',
         color=muted, fontsize=11)
axes = [fig.add_axes([.226, .22, .275, .498]), fig.add_axes([.54, .22, .421, .498])]
for ax, title in zip(axes, ['Earlier years', 'November and December 2026']):
    ax.set_title(title, fontsize=11, weight='bold', loc='left', color=ink, pad=12)
    ax.set_ylim(-.55, 2.55)
    ax.set_yticks([])
    ax.grid(axis='x', lw=.7, color='#dce6ea')
    ax.tick_params(axis='x', labelcolor=muted, labelsize=10, length=0, pad=7)
    ax.spines[:].set_visible(False)
    for y in range(3):
        ax.axhspan(y-.39, y+.39, color='#f1f6f8', zorder=-3)

axes[0].set_xlim(dt.date(2013, 1, 1), dt.date(2026, 1, 1))
years = [2013, 2016, 2019, 2022, 2025]
axes[0].set_xticks([dt.date(y, 7, 1) for y in years], years)
axes[1].set_xlim(dt.date(2026, 10, 31), dt.date(2026, 12, 19))
ticks = [dt.date(2026, 11, 1) + dt.timedelta(days=7*n) for n in range(7)]
axes[1].set_xticks(ticks, [f'{d:%b} {d.day}' if d.day < 8 else d.day for d in ticks])
for y, tag in enumerate(['CF059U2', 'P22sidW', 'P22rP03']):
    proposal = data['proposals'][tag]['tracklets']
    sent = [t for t in proposal.values() if t['submitted']]
    name, = {t['designation'] for t in sent if t['designation']}
    record = set(data['objects'][name]['obs80'])
    included = {s for t in sent if t['designation'] for s in t['obs80']}
    isolated = {s for t in sent if not t['designation'] for s in t['obs80']}
    assert included <= record and not isolated.intersection(record)
    count = sum(bool(t['designation']) for t in sent)
    axes[0].text(-.69, y+.06, name, transform=axes[0].get_yaxis_transform(),
                 fontsize=13, color=ink, weight='bold')
    axes[0].text(-.69, y-.24, f'{tag}   {count}/{len(sent)} tracks',
                 transform=axes[0].get_yaxis_transform(), color=muted, fontsize=10)
    for group, (marker, color, _), dy in zip([included, record-included, isolated], styles, [.17, 0, -.17]):
        days = {utc(line).date() for line in group}
        for d in {d if d.year == 2026 else dt.date(d.year, 7, 1) for d in days}:
            ax = axes[int(d.year == 2026)]
            ax.plot(d, y+dy, marker, markersize=6.6, mec='white', mew=.7, color=color, zorder=4)

handles = [Line2D([], [], marker=m, color=c, ls='', ms=8, label=s) for m, c, s in styles]
fig.legend(handles=handles, loc='lower center', bbox_to_anchor=(.5, .02), ncol=3,
           frameon=False, labelcolor=ink, handletextpad=.4, columnspacing=1.6, fontsize=10.5)
fig.savefig(HERE.parents[1] / 'assets' / HERE.name / 'arcs.png')
