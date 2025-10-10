gv=0
stt={
    'noll':0,
    'ett':1,
    'två':2,
    'tre':3,
    'fyra':4,
    'fem':5,
    'sex':6,
    'sju':7,
    'åtta':8,
    'nio':9,
    'tio':10,
    'skibidi':6.7,
    'sextiosju':67,
}

xi=(input('Skriv ett nummer [1-10]:'))
if xi.isdigit():
    x=int(xi)
else:
    x=stt.get(xi.lower(), None)
if x is not None:
    for gv in range(1, 11, +1):
        print('[',x*gv,']')
else:
    print('[...]')
