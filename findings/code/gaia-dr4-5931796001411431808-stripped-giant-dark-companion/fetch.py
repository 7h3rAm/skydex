import sys, os, subprocess, time
ids=[l.strip() for l in open(sys.argv[1]) if l.strip()]
for i in ids:
    fn=f'epochrv/{i}.csv'
    if os.path.exists(fn) and os.path.getsize(fn)>200: continue
    for a in range(3):
        r=subprocess.run(['curl','-s','--max-time','120','-o',fn,f'https://gea.esac.esa.int/data-server/data?ID=Gaia+DR4+{i}&RETRIEVAL_TYPE=EPOCH_PARAMETERS_RVS_SINGLE&FORMAT=csv'])
        if os.path.exists(fn) and os.path.getsize(fn)>200: break
        time.sleep(3)
    print(i, os.path.getsize(fn) if os.path.exists(fn) else -1, flush=True)
