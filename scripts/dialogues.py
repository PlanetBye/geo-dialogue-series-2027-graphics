import sys
R = sys.argv[1]
D = [
 dict(f='D1-legacy', n='01', date='21 January 2027', lead='#71ACB2', dark='#507D80',
      title='From project to legacy',
      sub='Synergies between EU projects, EuroGEO, GEO and Copernicus for in-situ data and knowledge – the example of the DEAL cluster',
      ai='Is your data AI-ready? Can AI identify, understand, access and reuse existing datasets?',
      motif='/_blob/73670beb40afbd582713574ddb13cd8a', alt='Separate project data streams merging into one continuous band'),
 dict(f='D2-machine-ready', n='02', date='11 February 2027', lead='#0060A9', dark='#0060A9',
      title='Making in-situ data FAIR, CARE and machine-ready',
      sub='The in-situ profile of the GEO Data Management Principles',
      ai='What do AI and ML users need from in-situ data: labels, uncertainty, provenance, licences?',
      motif='/_blob/429470efee75cac26ad16bbee09d76bb', alt='Organic field lines snapping onto a regular grid'),
 dict(f='D3-backbone', n='03', date='2 March 2027', lead='#008B7B', dark='#00705F',
      title='Sustaining the GEO infrastructure backbone',
      sub='Governance, partnerships, commitments and new sources',
      ai='Who is accountable when AI products rely on networks that are not sustained?',
      motif='/_blob/291240e12bab40c9f05c4cb00d9b61d9', alt='A dense backbone band carrying a row of observation stations'),
 dict(f='D4-ai-ready', n='04', date='15 April 2027', lead='#0060A9', dark='#00705F',
      title='Is the in-situ ecosystem ready for AI?',
      sub='Synthesis of the 2027 dialogues: testing the legacy checklist, DMP annex and governance messages against AI readiness',
      ai='In-situ data as fuel for AI models, an AI-readiness test, and who gets the credit',
      motif='/_blob/5af488acfefa7c95d785e2c384b9ff86', alt='Observation stations linked into a network above the terrain'),
]
T = open('/dev/stdin').read()
for d in D:
    s = T
    for k, v in d.items(): s = s.replace('%' + k + '%', v)
    open(f'{R}/{d["f"]}.dc.html', 'w').write(s)
