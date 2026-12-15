import subprocess, zipfile, io, os, sys
from concurrent.futures import ThreadPoolExecutor
def get(sid):
    u=lambda rt: f"https://gea.esac.esa.int/data-server/data?ID=Gaia+DR4+{sid}&RETRIEVAL_TYPE={rt}&FORMAT=csv"
    os.makedirs(f'ctrl/{sid}',exist_ok=True)
    b=subprocess.run(['curl','-s','--max-time','200',u('EPOCH_SPECTRUM_RVS')],capture_output=True).stdout
    try: zipfile.ZipFile(io.BytesIO(b)).extractall(f'ctrl/{sid}')
    except Exception as e: return sid,'zipfail'
    subprocess.run(['curl','-s','--max-time','200','-o',f'ctrl/{sid}_rv.csv',u('EPOCH_PARAMETERS_RVS_SINGLE')])
    return sid,len(os.listdir(f'ctrl/{sid}'))
ids=open(sys.argv[1]).read().split()
with ThreadPoolExecutor(8) as ex:
    for r in ex.map(get,ids): print(*r,flush=True)
