import pickle,json,glob
O={}
for f in glob.glob('../test/d/b-*.pkl'):
    for n,(v,t,w,k) in pickle.load(open(f,'rb')).items():
        if n[:2] in('g_','p_'): a,c=v.min(0),v.max(0); O[n]=[round(float(x),3) for x in (*a,*c)]
json.dump(O,open('wym.json','w'))
