# mklogo.py FOLDER: from easymint2-on-light.svg (Joshua's drawing) the versions derived from it
import re,sys,os
P=sys.argv[1]+'/'; t=open(P+'easymint2-on-light.svg',encoding='utf-8').read(); D,L='rgb(0,133,63)','rgb(140,198,63)'
w=lambda n,s:open(P+n,'w',encoding='utf-8',newline='\n').write(s)
i=t.index('<g transform="matrix(1.08267'); j=t.index('</g>\n        </g>\n    </g>\n</svg>') if '</g>\n        </g>\n    </g>\n</svg>' in t else None
assert j,'structure'
leaf=t[i:j+4]; head=t[:t.index('<g transform="matrix(2.900349')]; tail=t[j+4:]
# one colour: everything in it, check mark and 2 cut out (white, or black on dark)
for n,c,h in(('black','rgb(0,0,0)','white'),('white','white','rgb(0,0,0)')):
    # a gap between leaf and E: the leaf once more underneath, with a thick edge in the colour of the background
    edge=re.sub(r'fill:rgb\([^)]*\);','fill:HOLE;stroke:HOLE;stroke-width:13px;stroke-linejoin:round;',re.sub(r'<g transform="matrix\(0\.740828.*?</g>\s*','',leaf,flags=re.S))
    s=(t[:i]+edge+t[i:]).replace('fill:white','fill:HOLE').replace(D,c).replace(L,c).replace('HOLE',h)
    w('easymint2-%s.svg'%n,s)
ic=(head+leaf+tail).replace(L,D); ic=re.sub(r'viewBox="[^"]*"','viewBox="-6 -33 808 808"',ic); w('easymint2-icon.svg',ic); w('easymint2-icon-black.svg',ic.replace(D,'rgb(0,0,0)'))
